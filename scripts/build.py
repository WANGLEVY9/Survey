#!/usr/bin/env python3

import csv
import json
import re
import shutil
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
DOCS_DATA = ROOT / "docs" / "data"

DOMAIN_LABELS = {
    "ADS": "Autonomous driving",
    "UAV": "Uncrewed aerial vehicles",
    "Robotics": "Robotics",
    "Cross-domain": "Cross-domain",
}
RQ1_TITLES = ["Test Scenario Generation", "Test Execution", "Fault Localization and Diagnosis", "Test Repair"]
RQ2_TITLES = ["Prompt Engineering", "Fine-Tuning", "Retrieval-Augmented Generation", "Multi-Agent Collaboration", "Other Techniques"]
RQ3_TITLES = ["Hallucination Handling"]

VENUE_PATTERNS = [
    (r"Computer Vision and Pattern Recognition|\bCVPR\b", "CVPR"),
    (r"International Conference on Automated Software Engineering|\bASE\b", "ASE"),
    (r"International Conference on Software Engineering|\bICSE\b", "ICSE"),
    (r"Software Testing and Analysis|\bISSTA\b", "ISSTA"),
    (r"Conference on Robotics and Automation|\bICRA\b", "ICRA"),
    (r"Intelligent Robots and Systems|\bIROS\b", "IROS"),
    (r"Conference on Learning Representations|\bICLR\b", "ICLR"),
    (r"Conference on Robot Learning|\bCoRL\b", "CoRL"),
    (r"AAAI Conference on Artificial Intelligence|\bAAAI\b", "AAAI"),
    (r"Intelligent Vehicles Symposium|\bIV\b", "IEEE IV"),
    (r"Intelligent Transportation Systems|\bITSC\b", "IEEE ITSC"),
    (r"Robotics and Automation Letters", "IEEE RA-L"),
    (r"Transactions on Software Engineering", "IEEE TSE"),
    (r"Transactions on Intelligent Vehicles", "IEEE T-IV"),
    (r"Transactions on Intelligent Transportation Systems", "IEEE T-ITS"),
    (r"Transactions on Network Science and Engineering", "IEEE TNSE"),
    (r"International Conference on Human-Robot Interaction|\bHRI\b", "HRI"),
    (r"International Conference on Acoustics, Speech|\bICASSP\b", "ICASSP"),
    (r"European Conference on Computer Vision|\bECCV\b", "ECCV"),
    (r"International Conference on Computer Vision|\bICCV\b", "ICCV"),
    (r"Neural Information Processing Systems|\bNeurIPS\b", "NeurIPS"),
    (r"International Conference on Machine Learning|\bICML\b", "ICML"),
    (r"Foundations of Software Engineering|\bFSE\b", "FSE"),
    (r"Empirical Software Engineering and Measurement|\bESEM\b", "ESEM"),
]


def short_venue(paper):
    venue = paper["venue"]
    if not venue or venue == "CoRR":
        return "arXiv" if paper["arxiv"] or venue == "CoRR" else "Venue not recorded"
    for pattern, label in VENUE_PATTERNS:
        if re.search(pattern, venue, re.I):
            match = re.search(r"\b(20\d{2})\b", venue)
            return label + (" " + match.group(1) if match else "")
    if len(venue) <= 48:
        return venue
    return venue[:47].rstrip() + "…"


def load():
    paper_document = json.loads((DATA / "papers.json").read_text(encoding="utf-8"))
    assignment_document = json.loads((DATA / "assignments.json").read_text(encoding="utf-8"))
    return paper_document, assignment_document


def make_summary(paper_document, assignments):
    papers = paper_document["papers"]
    provenance = paper_document["provenance"]
    by_table = defaultdict(lambda: {"papers": set(), "assignments": 0, "rq": "", "table": 0})
    for item in assignments:
        title = item["table_title"]
        by_table[title]["papers"].add(item["paper_id"])
        by_table[title]["assignments"] += 1
        by_table[title]["rq"] = item["rq"]
        by_table[title]["table"] = item["table"]
    table_stats = []
    for title, value in sorted(by_table.items(), key=lambda pair: pair[1]["table"]):
        table_stats.append({
            "table": value["table"],
            "title": title,
            "rq": value["rq"],
            "studies": len(value["papers"]),
            "assignments": value["assignments"],
        })
    return {
        "studies": len(papers),
        "assignments": len(assignments),
        "domains": dict(sorted(Counter(paper["domain"] for paper in papers).items())),
        "years": {str(year): count for year, count in sorted(Counter(paper["year"] for paper in papers).items())},
        "rqs": {rq: len({paper["id"] for paper in papers if rq in paper["rqs"]}) for rq in ("RQ1", "RQ2", "RQ3")},
        "tables": table_stats,
        "with_doi": sum(bool(paper["doi"]) for paper in papers),
        "with_arxiv": sum(bool(paper["arxiv"]) for paper in papers),
        "verified_pdf": sum(paper["access_status"] == "已验证 PDF" for paper in papers),
        "manuscript_reported_total": provenance["manuscript_reported_total"],
        "snapshot": provenance["manuscript_snapshot"],
        "source_commit": provenance["manuscript_commit"],
        "reconciliation_note": provenance["reconciliation_note"],
    }


def write_csv(papers, assignments):
    with (DATA / "papers.csv").open("w", encoding="utf-8-sig", newline="") as handle:
        fields = ["id", "title", "year", "domain", "domains", "venue", "authors", "doi", "arxiv", "url", "pdf_url", "rqs", "citation_key", "citation_number", "access_status"]
        writer = csv.DictWriter(handle, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        for paper in papers:
            writer.writerow({
                "id": paper["id"],
                "title": paper["title"],
                "year": paper["year"],
                "domain": paper["domain"],
                "domains": "; ".join(paper["domains"]),
                "venue": paper["venue"],
                "authors": "; ".join(paper["authors"]),
                "doi": paper["doi"],
                "arxiv": paper["arxiv"],
                "url": paper["url"],
                "pdf_url": paper["pdf_url"],
                "rqs": "; ".join(paper["rqs"]),
                "citation_key": paper["citation_key"],
                "citation_number": paper["citation_number"],
                "access_status": paper["access_status"],
            })
    with (DATA / "assignments.csv").open("w", encoding="utf-8-sig", newline="") as handle:
        fields = ["id", "paper_id", "rq", "table", "table_title", "category", "domain", "description", "citation_key", "source_line"]
        writer = csv.DictWriter(handle, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        for item in assignments:
            writer.writerow({field: item[field] for field in fields})


def bib_escape(value):
    return value.replace("\\", " ").replace("\n", " ").replace("&", "\\&").replace("%", "\\%").replace("#", "\\#").replace("_", "\\_")


def write_bibtex(papers):
    entries = []
    for paper in papers:
        venue_text = paper["venue"].lower()
        entry_type = "article" if paper["arxiv"] and paper["venue"] in ("", "CoRR") else "inproceedings" if any(word in venue_text for word in ("conference", "proceedings", "symposium", "workshop")) else "article" if paper["venue"] else "misc"
        lines = ["@{}{{{},".format(entry_type, paper["citation_key"])]
        lines.append("  title = {{{{{}}}}},".format(bib_escape(paper["title"])))
        if paper["authors"]:
            lines.append("  author = {{{}}},".format(bib_escape(" and ".join(paper["authors"]))))
        lines.append("  year = {{{}}},".format(paper["year"]))
        if paper["venue"]:
            field = "journal" if entry_type == "article" else "booktitle" if entry_type == "inproceedings" else "note"
            lines.append("  {} = {{{}}},".format(field, bib_escape(paper["venue"])))
        if paper["arxiv"]:
            lines.append("  eprint = {{{}}},".format(paper["arxiv"]))
            lines.append("  archivePrefix = {arXiv},")
        if paper["doi"]:
            lines.append("  doi = {{{}}},".format(paper["doi"]))
        lines.append("  url = {{{}}},".format(paper["url"]))
        lines.append("  note = {{Catalog ID: {}; RQ: {}}}".format(paper["id"], ", ".join(paper["rqs"])))
        lines.append("}\n")
        entries.append("\n".join(lines))
    (DATA / "papers.bib").write_text("% Generated from data/papers.json; verify venue metadata before formal publication use.\n\n" + "\n".join(entries), encoding="utf-8")


def md(value):
    return str(value).replace("|", "\\|").replace("\n", " ").strip()


def paper_families(paper_id, assignments):
    relevant = [item for item in assignments if item["paper_id"] == paper_id]
    return {
        rq: sorted({item["table_title"] for item in relevant if item["rq"] == rq})
        for rq in ("RQ1", "RQ2", "RQ3")
    }


def write_catalog(paper_document, assignments, summary):
    papers = sorted(paper_document["papers"], key=lambda paper: (paper["domain"], -paper["year"], paper["title"].lower()))
    lines = [
        "# Paper catalog",
        "",
        "> This file is generated from `data/papers.json` and `data/assignments.json`. Edit those files—not this catalog.",
        "",
        "**{} studies · {} classification assignments · snapshot {}**".format(summary["studies"], summary["assignments"], summary["snapshot"]),
        "",
        "The catalog follows the ten RQ classification tables. A paper may have multiple labels. The current manuscript reports 131 included studies in §3.2, while the table-level source contains 135 unique studies; see [Data provenance](DATA.md).",
        "",
        "Use the [interactive explorer](https://wanglevy9.github.io/Survey/) for full-text search, combined filters, detailed category paths, and source links.",
        "",
    ]
    for domain in ("ADS", "UAV", "Robotics", "Cross-domain"):
        group = [paper for paper in papers if paper["domain"] == domain]
        lines.extend(["## {} ({})".format(DOMAIN_LABELS[domain], len(group)), "", "| Paper | Year | Venue | RQ1 | RQ2 | Reliability |", "|:---|---:|:---|:---|:---|:---|"])
        for paper in group:
            families = paper_families(paper["id"], assignments)
            title = "[{}]({})".format(md(paper["title"]), paper["url"])
            rq1 = "<br>".join(families["RQ1"]) or "—"
            rq2 = "<br>".join(families["RQ2"]) or "—"
            rq3 = "<br>".join(families["RQ3"]) or "—"
            lines.append("| {} | {} | {} | {} | {} | {} |".format(title, paper["year"], md(short_venue(paper)), md(rq1), md(rq2), md(rq3)))
        lines.append("")
    (ROOT / "CATALOG.md").write_text("\n".join(lines), encoding="utf-8")


def write_browser_data(paper_document, assignment_document, summary):
    DOCS_DATA.mkdir(parents=True, exist_ok=True)
    enriched = []
    for paper in paper_document["papers"]:
        record = dict(paper)
        record["venue_short"] = short_venue(paper)
        enriched.append(record)
    payload = {
        "schema_version": 1,
        "summary": summary,
        "provenance": paper_document["provenance"],
        "domain_labels": DOMAIN_LABELS,
        "taxonomy": {"RQ1": RQ1_TITLES, "RQ2": RQ2_TITLES, "RQ3": RQ3_TITLES},
        "papers": enriched,
        "assignments": assignment_document["assignments"],
    }
    (DOCS_DATA / "catalog.json").write_text(json.dumps(payload, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")


def sync_public_assets():
    public_figures = ROOT / "docs" / "assets" / "figures"
    public_figures.mkdir(parents=True, exist_ok=True)
    for source in (ROOT / "assets" / "figures").glob("*"):
        if source.suffix.lower() in (".svg", ".png"):
            shutil.copy2(source, public_figures / source.name)
    for filename in ("papers.json", "papers.csv", "assignments.csv", "papers.bib", "summary.json"):
        shutil.copy2(DATA / filename, DOCS_DATA / filename)


def update_readme(papers, summary):
    readme_path = ROOT / "README.md"
    if not readme_path.exists():
        return
    years = [paper["year"] for paper in papers]
    domains = summary["domains"]
    block = "\n".join([
        "<!-- BEGIN GENERATED SUMMARY -->",
        "| Measure | Value |",
        "|:---|---:|",
        "| Curated studies | **{}** |".format(summary["studies"]),
        "| Classification assignments | **{}** |".format(summary["assignments"]),
        "| Autonomous driving / UAV / robotics / cross-domain | **{} / {} / {} / {}** |".format(
            domains.get("ADS", 0), domains.get("UAV", 0), domains.get("Robotics", 0), domains.get("Cross-domain", 0)),
        "| Publication span | **{}–{}** |".format(min(years), max(years)),
        "| Records with DOI / arXiv identifier | **{} / {}** |".format(summary["with_doi"], summary["with_arxiv"]),
        "| Snapshot | **{}** |".format(summary["snapshot"]),
        "<!-- END GENERATED SUMMARY -->",
    ])
    content = readme_path.read_text(encoding="utf-8")
    updated = re.sub(r"<!-- BEGIN GENERATED SUMMARY -->.*?<!-- END GENERATED SUMMARY -->", block, content, flags=re.S)
    readme_path.write_text(updated, encoding="utf-8")


def main():
    paper_document, assignment_document = load()
    papers = paper_document["papers"]
    assignments = assignment_document["assignments"]
    summary = make_summary(paper_document, assignments)
    (DATA / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    write_csv(papers, assignments)
    write_bibtex(papers)
    write_catalog(paper_document, assignments, summary)
    write_browser_data(paper_document, assignment_document, summary)
    sync_public_assets()
    update_readme(papers, summary)
    print("Built exports for {} studies and {} assignments.".format(summary["studies"], summary["assignments"]))


if __name__ == "__main__":
    main()
