#!/usr/bin/env python3

import argparse
import difflib
import json
import os
import re
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
API_URL = "https://api.openalex.org/works"
SELECT = "id,doi,title,publication_year,publication_date,cited_by_count,type,primary_location,locations,abstract_inverted_index"

MODEL_PATTERNS = [
    ("GPT-4o-mini", r"\bGPT[-\s]?4o[-\s]?mini\b"),
    ("GPT-4o", r"\bGPT[-\s]?4o\b"),
    ("GPT-4V", r"\bGPT[-\s]?4V\b"),
    ("GPT-4", r"\bGPT[-\s]?4\b"),
    ("GPT-3.5", r"\bGPT[-\s]?3\.5\b"),
    ("GPT-5", r"\bGPT[-\s]?5\b"),
    ("ChatGPT", r"\bChatGPT\b"),
    ("Claude 3.5", r"\bClaude[-\s]?3\.5\b"),
    ("Claude 3", r"\bClaude[-\s]?3\b"),
    ("Claude 4", r"\bClaude[-\s]?4\b"),
    ("Gemini 1.5", r"\bGemini[-\s]?1\.5\b"),
    ("Gemini 2.5", r"\bGemini[-\s]?2\.5\b"),
    ("Gemini", r"\bGemini\b"),
    ("Llama 3", r"\bLlama[-\s]?3\b"),
    ("Llama 2", r"\bLlama[-\s]?2\b"),
    ("Llama", r"\bLlama\b"),
    ("Vicuna", r"\bVicuna\b"),
    ("Qwen2.5", r"\bQwen2\.5\b"),
    ("Qwen2.5-VL", r"\bQwen2\.5[-\s]?VL\b"),
    ("Qwen2-VL", r"\bQwen2[-\s]?VL\b"),
    ("Qwen", r"\bQwen\b"),
    ("InternVL", r"\bInternVL\b"),
    ("LLaVA", r"\bLLaVA\b"),
    ("Video-LLaMA", r"\bVideo[-\s]?LLaMA\b"),
    ("MiniGPT-4", r"\bMiniGPT[-\s]?4\b"),
    ("BLIP-2", r"\bBLIP[-\s]?2\b"),
    ("CLIP", r"\bCLIP\b"),
    ("DeepSeek", r"\bDeepSeek\b"),
    ("Mistral", r"\bMistral\b"),
    ("Phi", r"\bPhi[-\s]?\d\b"),
    ("CodeLlama", r"\bCodeLlama\b"),
    ("StarCoder", r"\bStarCoder\b"),
    ("T5", r"\bT5\b"),
    ("Stable Diffusion", r"\bStable Diffusion\b"),
    ("DDPM", r"\bDDPM\b"),
    ("DDIM", r"\bDDIM\b"),
    ("Sora", r"\bSora\b"),
    ("GAIA", r"\bGAIA[-\s]?\d?\b"),
    ("DriveDreamer", r"\bDriveDreamer\b"),
    ("MagicDrive", r"\bMagicDrive\b"),
    ("Panacea", r"\bPanacea\b"),
]


def normalize_title(value):
    return re.sub(r"[^a-z0-9]+", "", (value or "").lower())


def normalize_doi(value):
    return re.sub(r"^https?://(?:dx\.)?doi\.org/", "", value or "", flags=re.I).strip().lower()


def arxiv_from_url(value):
    match = re.search(r"arxiv\.org/(?:abs|pdf)/(\d{4}\.\d{4,5})(?:v\d+)?", value or "", re.I)
    return match.group(1) if match else ""


def request_json(url, api_key):
    headers = {"Accept": "application/json", "User-Agent": "UAS-Survey/1.0 (https://github.com/WANGLEVY9/Survey)"}
    if api_key:
        headers["Authorization"] = "Bearer " + api_key
    request = urllib.request.Request(url, headers=headers)
    for attempt in range(3):
        try:
            with urllib.request.urlopen(request, timeout=60) as response:
                return json.load(response), None
        except urllib.error.HTTPError as error:
            if error.code == 429 and attempt < 2:
                retry_after = error.headers.get("Retry-After")
                time.sleep(min(30, int(retry_after) if retry_after and retry_after.isdigit() else 2 ** attempt))
                continue
            return None, "HTTP {}".format(error.code)
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as error:
            if attempt < 2:
                time.sleep(2 ** attempt)
                continue
            return None, str(error)
    return None, "request failed"


def fetch_batch(dois, api_key):
    params = {
        "filter": "doi:" + "|".join(dois),
        "per_page": "100",
        "select": SELECT,
    }
    url = API_URL + "?" + urllib.parse.urlencode(params)
    return request_json(url, api_key)


def fetch_title(title, api_key):
    params = {
        "search.title": title,
        "per_page": "5",
        "select": SELECT,
    }
    url = API_URL + "?" + urllib.parse.urlencode(params)
    return request_json(url, api_key)


def fetch_title_batch(titles, api_key):
    query = " OR ".join('"' + title.replace('"', ' ') + '"' for title in titles)
    params = {
        "search.title": query,
        "per_page": "100",
        "select": SELECT,
    }
    url = API_URL + "?" + urllib.parse.urlencode(params)
    return request_json(url, api_key)


def reconstruct_abstract(inverted):
    if not inverted:
        return ""
    positions = []
    for word, indexes in inverted.items():
        for index in indexes:
            positions.append((index, word))
    positions.sort()
    return " ".join(word for _, word in positions)


def sentence_evidence(text, match_start, match_end):
    start = max(text.rfind(".", 0, match_start), text.rfind("\n", 0, match_start)) + 1
    end_candidates = [text.find(".", match_end), text.find("\n", match_end)]
    end_candidates = [value for value in end_candidates if value != -1]
    end = min(end_candidates) + 1 if end_candidates else min(len(text), match_end + 120)
    return text[start:end].strip()


def extract_models(title, abstract):
    text = (title or "") + "\n" + (abstract or "")
    found = {}
    for name, pattern in MODEL_PATTERNS:
        match = re.search(pattern, text, re.I)
        if match and name not in found:
            found[name] = {
                "name": name,
                "source": "title/abstract",
                "evidence": sentence_evidence(text, match.start(), match.end()),
            }
    return list(found.values())


def extract_model_families(title, abstract):
    text = ((title or "") + " " + (abstract or "")).lower()
    families = []
    if re.search(r"\bmllms?\b|multimodal large language models?|multi-modal and reasoning llms?", text):
        families.append("MLLM")
    if re.search(r"\bvlms?\b|\bvlas?\b|vision[-\s]language(?:[-\s]action)? models?", text):
        families.append("VLM")
    if re.search(r"\bllms?\b|large[-\s]language models?|\bgpt-[345]|\bchatgpt\b|\bclaude\b|\bllama\b", text):
        families.append("LLM")
    if re.search(r"\bdiffusion models?\b|\bdiffusion regeneration\b|\bscene-level diffusion\b|\bllm-guided diffusion\b", text):
        families.append("Diffusion Model")
    if re.search(r"\bworld models?\b|\bworldgym\b|\bdrivedreamer\b", text):
        families.append("World Model")
    return families


def clean_url(url):
    return (url or "").strip().rstrip(".,;:)")


def clean_hardware(value):
    cleaned = (value or "").strip()
    return "" if cleaned in ("-", "—", "–", "N/A", "n/a", "None", "none") else cleaned


def extract_urls(text):
    return [clean_url(u) for u in re.findall(r"https?://[^\s\)\]\"<>]+", text or "") if clean_url(u)]


def classify_url(url):
    lower = url.lower()
    if "github.com" in lower or "gitlab.com" in lower or "huggingface.co" in lower:
        return "code"
    if "arxiv.org" in lower or "doi.org" in lower or "ieeexplore" in lower or "acm.org" in lower or "springer" in lower or "sciencedirect" in lower:
        return "article"
    return "project"


def parse_reference_readme(path):
    if not path.exists():
        return {}
    content = path.read_text(encoding="utf-8")
    records = {}
    section_pattern = re.compile(r"<summary><strong>(.*?)</strong></summary>(.*?)</details>", re.S)
    for section in section_pattern.finditer(content):
        name = section.group(1)
        body = section.group(2)
        family = None
        if "LLM" in name and "VLM" not in name and "MLLM" not in name:
            family = "LLM"
        elif "MLLM" in name:
            family = "MLLM"
        elif "VLM" in name:
            family = "VLM"
        elif "Diffusion" in name:
            family = "Diffusion Model"
        elif "World" in name:
            family = "World Model"
        if not family:
            continue
        for line in body.splitlines():
            match = re.match(r"^\|\s*\[([^\]]+)\]\(([^)]+)\)\s*\|([^|]*)\|([^|]*)\|([^|]*)\|([^|]*)\|([^|]*)\|", line)
            if not match:
                continue
            title, url, date, venue, code_cell, hardware, citation = match.groups()
            links = re.findall(r"\[([^\]]+)\]\(([^)]+)\)", code_cell)
            code_url = ""
            project_url = ""
            for label, link in links:
                kind = classify_url(link)
                if kind == "code" and not code_url:
                    code_url = link
                elif kind == "project" and not project_url:
                    project_url = link
            record = {
                "title": title.strip(),
                "url": clean_url(url),
                "date": date.strip(),
                "venue": venue.strip(),
                "code_url": clean_url(code_url),
                "project_url": clean_url(project_url),
                "hardware": clean_hardware(hardware),
                "model_family": family,
                "reference_citation_count": citation.strip(),
            }
            arxiv = arxiv_from_url(url)
            if arxiv:
                records["arxiv:" + arxiv] = record
            records["title:" + normalize_title(title)] = record
    return records


def reference_match(paper, reference):
    if paper.get("arxiv") and "arxiv:" + paper["arxiv"] in reference:
        return reference["arxiv:" + paper["arxiv"]]
    return reference.get("title:" + normalize_title(paper["title"]))


def best_title_match(paper, results):
    target = normalize_title(paper["title"])
    best = None
    best_score = 0.0
    for work in results:
        candidate = normalize_title(work.get("title"))
        score = difflib.SequenceMatcher(None, target, candidate).ratio()
        year_ok = abs((work.get("publication_year") or 0) - paper["year"]) <= 1
        prefix_ok = len(target) > 30 and candidate.startswith(target) and year_ok
        if score > best_score and (score >= 0.98 or (score >= 0.92 and year_ok) or prefix_ok):
            best = work
            best_score = score
    return best, best_score


def apply_work(paper, work, match_status, checked_at):
    primary = work.get("primary_location") or {}
    source = primary.get("source") or {}
    abstract = reconstruct_abstract(work.get("abstract_inverted_index"))
    paper["openalex_id"] = work.get("id", "")
    paper["openalex_title"] = work.get("title", "")
    paper["openalex_match_status"] = match_status
    paper["publication_date"] = work.get("publication_date") or ""
    paper["citation_count"] = work.get("cited_by_count")
    paper["citation_source"] = "OpenAlex"
    paper["citation_checked_at"] = checked_at
    paper["abstract"] = abstract
    paper["abstract_source"] = "OpenAlex" if abstract else ""
    paper["venue_type"] = work.get("type") or ""
    paper["openalex_venue"] = source.get("display_name") or ""
    paper["models"] = extract_models(paper["title"], abstract)
    paper["models_reviewed"] = False
    paper["inferred_model_families"] = extract_model_families(paper["title"], abstract)
    urls = extract_urls(abstract)
    for location in work.get("locations") or []:
        if location.get("landing_page_url"):
            urls.append(location["landing_page_url"])
    for url in urls:
        kind = classify_url(url)
        if kind == "code" and not paper.get("code_url"):
            paper["code_url"] = url
        elif kind == "project" and not paper.get("project_url"):
            paper["project_url"] = url


S2_URL = "https://api.semanticscholar.org/graph/v1/paper/batch"
S2_FIELDS = "title,abstract,citationCount,influentialCitationCount,publicationDate,venue,externalIds,openAccessPdf"


def s2_id(paper):
    if paper.get("doi"):
        return "DOI:" + paper["doi"]
    if paper.get("arxiv"):
        return "ARXIV:" + paper["arxiv"]
    return ""


def fetch_s2_batch(ids, api_key):
    url = S2_URL + "?fields=" + S2_FIELDS
    headers = {"Content-Type": "application/json", "User-Agent": "UAS-Survey/1.0 (https://github.com/WANGLEVY9/Survey)"}
    if api_key:
        headers["x-api-key"] = api_key
    request = urllib.request.Request(url, data=json.dumps({"ids": ids}).encode(), headers=headers)
    for attempt in range(3):
        try:
            with urllib.request.urlopen(request, timeout=60) as response:
                return json.load(response), None
        except urllib.error.HTTPError as error:
            if error.code == 429 and attempt < 2:
                time.sleep(5 * (attempt + 1))
                continue
            return None, "HTTP {}".format(error.code)
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as error:
            if attempt < 2:
                time.sleep(2 ** attempt)
                continue
            return None, str(error)
    return None, "request failed"


def apply_s2_paper(paper, work, checked_at):
    external = work.get("externalIds") or {}
    abstract = work.get("abstract") or ""
    paper["s2_paper_id"] = work.get("paperId", "")
    paper["s2_title"] = work.get("title", "")
    paper["s2_match_status"] = "identifier"
    paper["publication_date"] = work.get("publicationDate") or ""
    paper["citation_count"] = work.get("citationCount")
    paper["influential_citation_count"] = work.get("influentialCitationCount")
    paper["citation_source"] = "Semantic Scholar"
    paper["citation_checked_at"] = checked_at
    paper["abstract"] = abstract
    paper["abstract_source"] = "Semantic Scholar" if abstract else ""
    paper["s2_venue"] = work.get("venue") or ""
    paper["models"] = extract_models(paper["title"], abstract)
    paper["models_reviewed"] = False
    paper["inferred_model_families"] = extract_model_families(paper["title"], abstract)
    urls = extract_urls(abstract)
    pdf = (work.get("openAccessPdf") or {}).get("url")
    if pdf:
        urls.append(pdf)
    for url in urls:
        kind = classify_url(url)
        if kind == "code" and not paper.get("code_url"):
            paper["code_url"] = url
        elif kind == "project" and not paper.get("project_url"):
            paper["project_url"] = url
    if external.get("ArXiv") and not paper.get("arxiv"):
        paper["arxiv"] = external["ArXiv"]
    if external.get("DOI") and not paper.get("doi"):
        paper["doi"] = external["DOI"]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--reference-readme", type=Path, default=Path("/tmp/FM-AD-Survey-README.md"))
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    checked_at = datetime.now(timezone.utc).date().isoformat()
    api_key = os.environ.get("S2_API_KEY", "").strip()

    document = json.loads((DATA / "papers.json").read_text(encoding="utf-8"))
    papers = document["papers"]
    reference = parse_reference_readme(args.reference_readme)

    id_map = {}
    for paper in papers:
        identifier = s2_id(paper)
        if identifier:
            id_map.setdefault(identifier, []).append(paper)

    errors = []
    matched = {}
    ids = list(id_map)
    for index in range(0, len(ids), 100):
        chunk = ids[index:index + 100]
        payload, error = fetch_s2_batch(chunk, api_key)
        if error:
            errors.append("s2 batch {}: {}".format(index // 100 + 1, error))
            continue
        for identifier, work in zip(chunk, payload):
            if work:
                matched[identifier] = work
        time.sleep(3)

    for paper in papers:
        identifier = s2_id(paper)
        work = matched.get(identifier)
        if work:
            apply_s2_paper(paper, work, checked_at)
        else:
            paper.setdefault("s2_match_status", "unmatched")
            paper.setdefault("citation_count", None)
            paper.setdefault("citation_source", "")
            paper.setdefault("citation_checked_at", checked_at)
            paper.setdefault("models", [])
            paper.setdefault("models_reviewed", False)
            paper.setdefault("inferred_model_families", [])

    fallback = [paper for paper in papers if paper.get("s2_match_status") == "unmatched" and paper.get("arxiv") and s2_id(paper) != "ARXIV:" + paper["arxiv"]]
    fallback_ids = ["ARXIV:" + paper["arxiv"] for paper in fallback]
    for index in range(0, len(fallback_ids), 100):
        chunk = fallback_ids[index:index + 100]
        payload, error = fetch_s2_batch(chunk, api_key)
        if error:
            errors.append("s2 arxiv fallback {}: {}".format(index // 100 + 1, error))
            continue
        for identifier, work in zip(chunk, payload):
            if work:
                matched[identifier] = work
        time.sleep(3)
    for paper in fallback:
        work = matched.get("ARXIV:" + paper["arxiv"])
        if work:
            apply_s2_paper(paper, work, checked_at)

    for paper in papers:
        ref = reference_match(paper, reference)
        inferred = paper.get("inferred_model_families", [])
        if ref:
            paper["reference_match"] = True
            paper["model_families"] = sorted(set([ref["model_family"]] + inferred))
            if ref.get("code_url") and not paper.get("code_url"):
                paper["code_url"] = ref["code_url"]
            if ref.get("project_url") and not paper.get("project_url"):
                paper["project_url"] = ref["project_url"]
            if ref.get("hardware"):
                paper["hardware"] = ref["hardware"]
        else:
            paper.setdefault("reference_match", False)
            paper["model_families"] = sorted(set(inferred))
        if not paper.get("code_url") and classify_url(paper.get("url", "")) == "code":
            paper["code_url"] = paper["url"]
        if not paper.get("project_url") and classify_url(paper.get("url", "")) == "project":
            paper["project_url"] = paper["url"]

    document["provenance"]["metadata_enriched_at"] = checked_at
    assignment_document = json.loads((DATA / "assignments.json").read_text(encoding="utf-8"))
    assignment_document["provenance"]["metadata_enriched_at"] = checked_at
    report = {
        "checked_at": checked_at,
        "source": "Semantic Scholar",
        "papers": len(papers),
        "identifier_matched": sum(p.get("s2_match_status") == "identifier" for p in papers),
        "unmatched": sum(p.get("s2_match_status") == "unmatched" for p in papers),
        "with_citation_count": sum(p.get("citation_count") is not None for p in papers),
        "with_abstract": sum(bool(p.get("abstract")) for p in papers),
        "with_models": sum(bool(p.get("models") or p.get("model_families")) for p in papers),
        "with_code_or_project": sum(bool(p.get("code_url") or p.get("project_url")) for p in papers),
        "reference_matches": sum(bool(p.get("reference_match")) for p in papers),
        "errors": errors,
    }
    print(json.dumps(report, indent=2))
    if not args.dry_run:
        (DATA / "papers.json").write_text(json.dumps(document, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        (DATA / "assignments.json").write_text(json.dumps(assignment_document, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        (DATA / "enrichment_report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
