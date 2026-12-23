#!/usr/bin/env python3

import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
DOMAINS = {"ADS", "UAV", "Robotics", "Cross-domain"}
RQS = {"RQ1", "RQ2", "RQ3"}
TABLE_RQS = {
    1: "RQ1", 2: "RQ1", 3: "RQ1", 4: "RQ1",
    5: "RQ2", 6: "RQ2", 7: "RQ2", 8: "RQ2", 9: "RQ2",
    10: "RQ3",
}


def require(condition, message, errors):
    if not condition:
        errors.append(message)


def valid_url(value):
    if not value:
        return True
    parsed = urlparse(value)
    return parsed.scheme in ("http", "https") and bool(parsed.netloc)


def main():
    errors = []
    paper_document = json.loads((DATA / "papers.json").read_text(encoding="utf-8"))
    assignment_document = json.loads((DATA / "assignments.json").read_text(encoding="utf-8"))
    candidate_document = json.loads((DATA / "candidates.json").read_text(encoding="utf-8"))
    papers = paper_document["papers"]
    assignments = assignment_document["assignments"]

    ids = [paper.get("id") for paper in papers]
    citation_keys = [paper.get("citation_key") for paper in papers]
    require(len(ids) == len(set(ids)), "Duplicate paper IDs", errors)
    require(len(citation_keys) == len(set(citation_keys)), "Duplicate citation keys", errors)
    require(all(re.fullmatch(r"P\d{3}", value or "") for value in ids), "Paper IDs must use the P### format", errors)
    require(paper_document["provenance"]["catalog_total"] == len(papers), "Paper provenance total is stale", errors)
    require(assignment_document["provenance"]["assignment_total"] == len(assignments), "Assignment provenance total is stale", errors)
    require(paper_document["provenance"] == assignment_document["provenance"], "Paper and assignment provenance differ", errors)

    by_paper = defaultdict(list)
    for index, paper in enumerate(papers):
        label = paper.get("id", f"row {index + 1}")
        for field in ("title", "url", "citation_key", "domain"):
            require(bool(paper.get(field)), f"{label}: missing {field}", errors)
        require(isinstance(paper.get("year"), int) and 2020 <= paper["year"] <= 2100, f"{label}: invalid year", errors)
        require(paper.get("domain") in DOMAINS, f"{label}: invalid primary domain", errors)
        require(set(paper.get("domains", [])) <= DOMAINS and paper.get("domains"), f"{label}: invalid assigned domains", errors)
        require(set(paper.get("rqs", [])) <= RQS and paper.get("rqs"), f"{label}: invalid RQs", errors)
        require(valid_url(paper.get("url")), f"{label}: invalid article URL", errors)
        require(valid_url(paper.get("pdf_url", "")), f"{label}: invalid PDF URL", errors)
        if paper.get("doi"):
            require(re.fullmatch(r"10\.\d{4,9}/\S+", paper["doi"], re.I) is not None, f"{label}: invalid DOI", errors)
        if paper.get("arxiv"):
            require(re.fullmatch(r"\d{4}\.\d{4,5}", paper["arxiv"]) is not None, f"{label}: invalid arXiv identifier", errors)
        if "arxiv.org/" in (paper.get("url", "") + paper.get("pdf_url", "")):
            require(bool(paper.get("arxiv")), f"{label}: arXiv URL is missing its normalized identifier", errors)
        require(isinstance(paper.get("authors"), list), f"{label}: authors must be a list", errors)
        require(paper.get("record_status") == "classified", f"{label}: invalid record status", errors)
        if paper.get("citation_count") is not None:
            require(isinstance(paper["citation_count"], int) and paper["citation_count"] >= 0, f"{label}: invalid citation count", errors)
        require(isinstance(paper.get("models", []), list), f"{label}: models must be a list", errors)
        require(isinstance(paper.get("model_families", []), list), f"{label}: model_families must be a list", errors)
        require(valid_url(paper.get("code_url", "")), f"{label}: invalid code URL", errors)
        require(valid_url(paper.get("project_url", "")), f"{label}: invalid project URL", errors)

    assignment_ids = [item.get("id") for item in assignments]
    require(len(assignment_ids) == len(set(assignment_ids)), "Duplicate assignment IDs", errors)
    known_ids = set(ids)
    table_titles = {}
    for index, item in enumerate(assignments):
        label = item.get("id", f"assignment row {index + 1}")
        require(item.get("paper_id") in known_ids, f"{label}: unknown paper {item.get('paper_id')}", errors)
        require(item.get("rq") in RQS, f"{label}: invalid RQ", errors)
        require(TABLE_RQS.get(item.get("table")) == item.get("rq"), f"{label}: table/RQ mismatch", errors)
        require(item.get("domain") in DOMAINS - {"Cross-domain"}, f"{label}: assignment domain must be concrete", errors)
        require(bool(item.get("category")), f"{label}: empty category", errors)
        require(item.get("category_path") == [part.strip() for part in item.get("category", "").split("›") if part.strip()], f"{label}: category path mismatch", errors)
        title = item.get("table_title")
        if item.get("table") in table_titles:
            require(table_titles[item["table"]] == title, f"{label}: inconsistent table title", errors)
        table_titles[item.get("table")] = title
        by_paper[item.get("paper_id")].append(item)

    for paper in papers:
        related = by_paper[paper["id"]]
        require(bool(related), f"{paper['id']}: no assignments", errors)
        require(paper.get("assignment_count") == len(related), f"{paper['id']}: stale assignment_count", errors)
        require(paper.get("rqs") == sorted({item["rq"] for item in related}), f"{paper['id']}: stale RQ list", errors)
        require(paper.get("domains") == sorted({item["domain"] for item in related}), f"{paper['id']}: stale assigned domains", errors)
        require(paper.get("table_numbers") == sorted({item["table"] for item in related}), f"{paper['id']}: stale table numbers", errors)
        if paper["domain"] == "Cross-domain":
            require(len(paper["domains"]) > 1, f"{paper['id']}: cross-domain record has fewer than two domains", errors)

    candidates = candidate_document.get("candidates", [])
    require(isinstance(candidates, list), "Candidates must be a list", errors)
    known_dois = {paper.get("doi", "").lower() for paper in papers if paper.get("doi")}
    known_arxiv = {paper.get("arxiv", "").lower() for paper in papers if paper.get("arxiv")}
    for index, candidate in enumerate(candidates):
        label = candidate.get("openalex_id", f"candidate row {index + 1}")
        require(candidate.get("review_status") in {"pending", "rejected", "deferred"}, f"{label}: automation may not mark a candidate accepted", errors)
        require(bool(candidate.get("title")), f"{label}: missing title", errors)
        require(valid_url(candidate.get("url")), f"{label}: invalid URL", errors)
        if candidate.get("doi"):
            require(candidate["doi"].lower() not in known_dois, f"{label}: DOI already exists in canonical catalog", errors)
        if candidate.get("arxiv"):
            require(candidate["arxiv"].lower() not in known_arxiv, f"{label}: arXiv ID already exists in canonical catalog", errors)

    if errors:
        print("Data validation failed:", file=sys.stderr)
        for error in errors:
            print(" - " + error, file=sys.stderr)
        raise SystemExit(1)

    print("Validated {} papers, {} assignments, and {} review candidates.".format(len(papers), len(assignments), len(candidates)))
    print("Primary domains:", dict(sorted(Counter(paper["domain"] for paper in papers).items())))
    print("Manuscript reported total: {}; table catalog total: {} (documented reconciliation difference)".format(
        paper_document["provenance"]["manuscript_reported_total"], len(papers)))


if __name__ == "__main__":
    main()
