#!/usr/bin/env python3

import argparse
import json
import os
import re
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
API_URL = "https://api.openalex.org/works"
QUERIES = {
    "ADS": '("large language model" OR "vision-language model") AND ("autonomous driving" OR "autonomous vehicle") AND testing',
    "UAV": '("large language model" OR "vision-language model") AND (drone OR UAV) AND testing',
    "Robotics": '("large language model" OR "vision-language model") AND (robot OR robotics) AND testing',
    "Cross-domain": '("large language model" OR "vision-language model") AND "autonomous system" AND ("fault diagnosis" OR "test repair")',
}


def normalize_title(value):
    return re.sub(r"[^a-z0-9]+", "", (value or "").lower())


def normalize_doi(value):
    return re.sub(r"^https?://(?:dx\.)?doi\.org/", "", value or "", flags=re.I).strip().lower()


def arxiv_from_url(value):
    match = re.search(r"arxiv\.org/(?:abs|pdf)/(\d{4}\.\d{4,5})(?:v\d+)?", value or "", re.I)
    return match.group(1) if match else ""


def catalog_keys(papers):
    keys = set()
    for paper in papers:
        if paper.get("doi"):
            keys.add("doi:" + normalize_doi(paper["doi"]))
        if paper.get("arxiv"):
            keys.add("arxiv:" + paper["arxiv"].lower())
        keys.add("title:" + normalize_title(paper["title"]))
    return keys


def candidate_keys(candidate):
    keys = {"title:" + normalize_title(candidate.get("title"))}
    if candidate.get("doi"):
        keys.add("doi:" + normalize_doi(candidate["doi"]))
    if candidate.get("arxiv"):
        keys.add("arxiv:" + candidate["arxiv"].lower())
    return keys


def work_to_candidate(work, query_name, discovered_on):
    primary = work.get("primary_location") or {}
    doi = normalize_doi(work.get("doi"))
    landing = primary.get("landing_page_url") or ""
    url = landing or ("https://doi.org/" + doi if doi else work.get("id", ""))
    arxiv = arxiv_from_url(" ".join([landing, primary.get("pdf_url") or "", url]))
    authors = []
    for authorship in work.get("authorships") or []:
        name = ((authorship.get("author") or {}).get("display_name") or "").strip()
        if name:
            authors.append(name)
    return {
        "openalex_id": work.get("id", ""),
        "title": (work.get("title") or "").strip(),
        "year": work.get("publication_year"),
        "publication_date": work.get("publication_date") or "",
        "authors": authors,
        "doi": doi,
        "arxiv": arxiv,
        "url": url,
        "venue": ((primary.get("source") or {}).get("display_name") or ""),
        "work_type": work.get("type") or "",
        "discovered_by": [query_name],
        "discovered_on": discovered_on,
        "review_status": "pending",
        "review_note": "",
    }


def merge_candidates(existing, incoming, known_keys):
    merged = {}
    for candidate in existing:
        keys = candidate_keys(candidate)
        if keys & known_keys:
            continue
        identity = next(iter(sorted(keys)), candidate.get("openalex_id"))
        merged[identity] = candidate
    for candidate in incoming:
        keys = candidate_keys(candidate)
        if keys & known_keys:
            continue
        matched = None
        for identity, current in merged.items():
            if candidate_keys(current) & keys:
                matched = identity
                break
        if matched:
            current = merged[matched]
            current["discovered_by"] = sorted(set(current.get("discovered_by", []) + candidate["discovered_by"]))
            for field in ("url", "venue", "work_type", "publication_date"):
                if not current.get(field) and candidate.get(field):
                    current[field] = candidate[field]
        else:
            identity = next(iter(sorted(keys)), candidate.get("openalex_id"))
            merged[identity] = candidate
    return sorted(merged.values(), key=lambda item: (item.get("publication_date", ""), item.get("title", "")), reverse=True)


def fetch_query(query_name, query, since, api_key):
    params = {
        "search.title_and_abstract": query,
        "filter": "from_publication_date:" + since,
        "sort": "publication_date:desc",
        "per_page": "100",
        "page": "1",
        "select": "id,doi,title,publication_year,publication_date,primary_location,authorships,type",
    }
    if api_key:
        params["api_key"] = api_key
    url = API_URL + "?" + urllib.parse.urlencode(params)
    request = urllib.request.Request(url, headers={
        "Accept": "application/json",
        "User-Agent": "UAS-Survey/1.0 (https://github.com/WANGLEVY9/Survey)",
    })
    for attempt in range(3):
        try:
            with urllib.request.urlopen(request, timeout=45) as response:
                return json.load(response), None
        except urllib.error.HTTPError as error:
            if error.code == 429 and attempt < 2:
                retry_after = error.headers.get("Retry-After")
                time.sleep(min(30, int(retry_after) if retry_after and retry_after.isdigit() else 2 ** attempt))
                continue
            return None, "{}: HTTP {}".format(query_name, error.code)
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as error:
            if attempt < 2:
                time.sleep(2 ** attempt)
                continue
            return None, "{}: {}".format(query_name, error)
    return None, query_name + ": request failed"


def main():
    parser = argparse.ArgumentParser(description="Discover candidate papers without promoting them into the curated catalog.")
    parser.add_argument("--since", help="Earliest publication date (YYYY-MM-DD); defaults to --days ago.")
    parser.add_argument("--days", type=int, default=35)
    parser.add_argument("--output", type=Path, default=ROOT / "data" / "candidates.json")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    since = args.since or (datetime.now(timezone.utc) - timedelta(days=args.days)).date().isoformat()
    datetime.strptime(since, "%Y-%m-%d")
    discovered_on = datetime.now(timezone.utc).date().isoformat()

    paper_document = json.loads((ROOT / "data" / "papers.json").read_text(encoding="utf-8"))
    known_keys = catalog_keys(paper_document["papers"])
    if args.output.exists():
        existing_document = json.loads(args.output.read_text(encoding="utf-8"))
        existing = existing_document.get("candidates", [])
    else:
        existing = []

    incoming = []
    errors = []
    costs = []
    api_key = os.environ.get("OPENALEX_API_KEY", "").strip()
    for query_name, query in QUERIES.items():
        payload, error = fetch_query(query_name, query, since, api_key)
        if error:
            errors.append(error)
            continue
        meta = payload.get("meta", {})
        if meta.get("timed_out"):
            errors.append(query_name + ": OpenAlex marked this search as incomplete (timed_out); no records from this query were imported")
            continue
        if meta.get("cost_usd") is not None:
            costs.append(float(meta["cost_usd"]))
        for work in payload.get("results", []):
            if work.get("title"):
                incoming.append(work_to_candidate(work, query_name, discovered_on))
        if payload.get("meta", {}).get("count", 0) > len(payload.get("results", [])):
            errors.append(query_name + ": truncated to the first 100 results; narrow the date window for complete coverage")
        time.sleep(0.15)

    if not incoming and len(errors) == len(QUERIES):
        raise SystemExit("Discovery failed for every query; the existing review queue was not changed.\n" + "\n".join(errors))
    candidates = merge_candidates(existing, incoming, known_keys)
    report = {
        "schema_version": 1,
        "description": "Newly discovered works awaiting human scope and classification review. Automation must never mark a candidate accepted.",
        "discovery": {
            "since": since,
            "run_date": discovered_on,
            "queries": sorted(QUERIES),
            "new_records_retrieved": len(incoming),
            "pending_candidates": sum(item.get("review_status") == "pending" for item in candidates),
            "reported_cost_usd": round(sum(costs), 6),
            "warnings": errors,
        },
        "candidates": candidates,
    }
    print(json.dumps(report["discovery"], indent=2))
    print("Review queue: {} candidates (dry-run={})".format(len(candidates), args.dry_run))
    if not args.dry_run:
        args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
