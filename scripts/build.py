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
    (r"^arXiv(?:\.org|\s+preprint.*)?$", "arXiv"),
    (r"Computer Vision and Pattern Recognition|\bCVPR\b|\bCVPRW\b", "CVPR"),
    (r"International Conference on Automated Software Engineering|\bASE\b", "ASE"),
    (r"AI Foundation Models and Software Engineering|\bFORGE\b", "FORGE"),
    (r"International Conference on Software Engineering|\bICSE\b", "ICSE"),
    (r"Software Testing and Analysis|\bISSTA\b", "ISSTA"),
    (r"Software Analysis,?\s*Evolution and Reengineering|\bSANER\b", "IEEE SANER"),
    (r"Software Reliability Engineering|\bISSRE\b", "IEEE ISSRE"),
    (r"Asia-Pacific Software Engineering Conference|\bAPSEC\b", "APSEC"),
    (r"Association for Computational Linguistics|\bACL\b", "ACL"),
    (r"Empirical Methods in Natural Language Processing|\bEMNLP\b", "EMNLP"),
    (r"Robotics:\s*Science and Systems|\bRSS\b", "RSS"),
    (r"Conference on Robotics and Automation|\bICRA\b", "ICRA"),
    (r"Intelligent Robots and Systems|\bIROS\b", "IROS"),
    (r"Conference on Learning Representations|\bICLR\b", "ICLR"),
    (r"Conference on Robot Learning|\bCoRL\b", "CoRL"),
    (r"AAAI Conference on Artificial Intelligence|\bAAAI\b", "AAAI"),
    (r"Intelligent Vehicles Symposium|\bIV\b", "IEEE IV"),
    (r"Intelligent Transportation Systems|\bITSC\b", "IEEE ITSC"),
    (r"Robotics and Automation Letters|Robotics Autom\.\s*Lett\.", "IEEE RA-L"),
    (r"Transactions on Software Engineering|Trans\.\s*Software Eng\.", "IEEE TSE"),
    (r"Transactions on Systems,? Man,? and Cybernetics", "IEEE T-SMC"),
    (r"Transactions on Cognitive Communications", "IEEE TCCN"),
    (r"Vehicular Technology Magazine", "IEEE VTM"),
    (r"Military Communications Conference|\bMILCOM\b", "IEEE MILCOM"),
    (r"Integrated Communications, Navigation and Surveillance|\bICNS\b", "IEEE ICNS"),
    (r"Smart Transportation and City Engineering|\bSTCE\b", "STCE"),
    (r"Mechatronics Technology and Intelligent Manufacturing|\bICMTIM\b", "ICMTIM"),
    (r"Communication and Signal Processing|\bICCSP\b", "ICCSP"),
    (r"Advanced Algorithms and Control Engineering|\bICAACE\b", "ICAACE"),
    (r"Web Information Systems and Applications|\bWISA\b", "WISA"),
    (r"^Automated Software Engineering$", "Autom. Softw. Eng."),
    (r"Communications in Transportation Research", "Commun. Transp. Res."),
    (r"Transportation Research Part E", "Transp. Res. Part E"),
    (r"Transportmetrica A", "Transportmetrica A"),
    (r"Eastern-European Journal of Enterprise Technologies", "EEJET"),
    (r"Journal of Engineering Design", "J. Eng. Des."),
    (r"Transactions on Intelligent Vehicles", "IEEE T-IV"),
    (r"Transactions on Intelligent Transportation Systems", "IEEE T-ITS"),
    (r"Transactions on Network Science and Engineering|\bTNSE\b", "IEEE TNSE"),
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
    venue = (paper["venue"] or paper.get("s2_venue", "") or "").strip()
    if not venue or venue == "CoRR":
        if paper.get("arxiv") or venue == "CoRR":
            return "arXiv"
        if "ssrn.com" in (paper.get("url") or "").lower():
            return "SSRN"
        return "Preprint"
    for pattern, label in VENUE_PATTERNS:
        if re.search(pattern, venue, re.I):
            if label == "arXiv":
                return "arXiv"
            match = re.search(r"\b(20\d{2})\b", venue)
            return label + (" " + match.group(1) if match else "")
    if len(venue) <= 36:
        return venue
    return venue[:35].rstrip() + "…"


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
        "with_citation_count": sum(paper.get("citation_count") is not None for paper in papers),
        "with_abstract": sum(bool(paper.get("abstract")) for paper in papers),
        "with_models": sum(bool(paper.get("models") or paper.get("model_families")) for paper in papers),
        "with_code_or_project": sum(bool(paper.get("code_url") or paper.get("project_url")) for paper in papers),
        "metadata_enriched_at": provenance.get("metadata_enriched_at", ""),
        "manuscript_reported_total": provenance["manuscript_reported_total"],
        "snapshot": provenance["manuscript_snapshot"],
        "source_commit": provenance["manuscript_commit"],
        "reconciliation_note": provenance["reconciliation_note"],
    }


def write_csv(papers, assignments):
    with (DATA / "papers.csv").open("w", encoding="utf-8-sig", newline="") as handle:
        fields = ["id", "title", "year", "publication_date", "domain", "domains", "venue", "authors", "doi", "arxiv", "url", "pdf_url", "code_url", "project_url", "hardware", "model_families", "models", "citation_count", "citation_source", "citation_checked_at", "rqs", "citation_key", "citation_number", "access_status", "s2_paper_id", "s2_match_status"]
        writer = csv.DictWriter(handle, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        for paper in papers:
            writer.writerow({
                "id": paper["id"],
                "title": paper["title"],
                "year": paper["year"],
                "publication_date": paper.get("publication_date", ""),
                "domain": paper["domain"],
                "domains": "; ".join(paper["domains"]),
                "venue": paper["venue"],
                "authors": "; ".join(paper["authors"]),
                "doi": paper["doi"],
                "arxiv": paper["arxiv"],
                "url": paper["url"],
                "pdf_url": paper["pdf_url"],
                "code_url": paper.get("code_url", ""),
                "project_url": paper.get("project_url", ""),
                "hardware": paper.get("hardware", ""),
                "model_families": "; ".join(paper.get("model_families", [])),
                "models": "; ".join(model["name"] for model in paper.get("models", [])),
                "citation_count": paper.get("citation_count"),
                "citation_source": paper.get("citation_source", ""),
                "citation_checked_at": paper.get("citation_checked_at", ""),
                "rqs": "; ".join(paper["rqs"]),
                "citation_key": paper["citation_key"],
                "citation_number": paper["citation_number"],
                "access_status": paper["access_status"],
                "s2_paper_id": paper.get("s2_paper_id", ""),
                "s2_match_status": paper.get("s2_match_status", ""),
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


def date_display(paper):
    return paper.get("publication_date") or str(paper["year"])


def model_display(paper):
    names = [model["name"] for model in paper.get("models", [])]
    if names:
        return ", ".join(names)
    families = paper.get("model_families", [])
    return ", ".join(families) if families else "—"


def code_display(paper):
    links = []
    if paper.get("code_url"):
        links.append("[🔗 Code]({})".format(paper["code_url"]))
    if paper.get("project_url"):
        links.append("[🌐 Project]({})".format(paper["project_url"]))
    hw = (paper.get("hardware") or "").strip()
    if hw and hw not in ("-", "—", "–", "N/A", "n/a"):
        links.append("💻 {}".format(hw))
    return " · ".join(links) if links else "—"


DOMAIN_EMOJI = {"ADS": "🚗", "UAV": "🛸", "Robotics": "🤖", "Cross-domain": "🔀"}


def rq_display(paper, assignments):
    families = paper_families(paper["id"], assignments)
    parts = []
    for rq in ("RQ1", "RQ2", "RQ3"):
        if families[rq]:
            parts.append("{}: {}".format(rq, "; ".join(families[rq])))
    return "<br>".join(parts) if parts else "—"


def catalog_table(group, assignments):
    lines = ["| Paper | Date | Venue | RQ families | Models / family | Code / Hardware | Citations |", "|:---|:---:|:---|:---|:---|:---|---:|"]
    for paper in group:
        title = "[{}]({})".format(md(paper["title"]), paper["url"])
        citations = paper.get("citation_count")
        citations = str(citations) if citations is not None else "—"
        lines.append("| {} | {} | {} | {} | {} | {} | {} |".format(
            title, date_display(paper), md(short_venue(paper)),
            md(rq_display(paper, assignments)), md(model_display(paper)), md(code_display(paper)), citations))
    return lines


def write_catalog(paper_document, assignments, summary):
    papers = sorted(paper_document["papers"], key=lambda paper: (paper["domain"], -paper["year"], paper["title"].lower()))
    lines = [
        "# Paper catalog",
        "",
        "> This file is generated from `data/papers.json` and `data/assignments.json`. Edit those files—not this catalog.",
        "",
        "**{} studies · {} classification assignments · snapshot {}**".format(summary["studies"], summary["assignments"], summary["snapshot"]),
        "",
        "Citation counts are Semantic Scholar snapshots checked on {}. Model names are title/abstract mentions unless explicitly reviewed; model families may be inferred. Code/project links are included only when recorded or verified.".format(summary.get("metadata_enriched_at") or "an unrecorded date"),
        "",
        "The catalog follows the ten RQ classification tables. A paper may have multiple labels. The current manuscript reports 131 included studies in §3.2, while the table-level source contains 135 unique studies; see [Data provenance](DATA.md).",
        "",
        "Use the [interactive explorer](https://wanglevy9.github.io/Survey/) for metadata search, combined filters, detailed category paths, and source links.",
        "",
    ]
    for domain in ("ADS", "UAV", "Robotics", "Cross-domain"):
        group = [paper for paper in papers if paper["domain"] == domain]
        lines.extend(["## {} {} ({})".format(DOMAIN_EMOJI[domain], DOMAIN_LABELS[domain], len(group)), ""])
        lines.extend(catalog_table(group, assignments))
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
        if source.suffix.lower() in (".svg", ".png", ".pdf"):
            shutil.copy2(source, public_figures / source.name)
    for filename in ("papers.json", "papers.csv", "assignments.csv", "papers.bib", "summary.json", "resources.json"):
        if (DATA / filename).exists():
            shutil.copy2(DATA / filename, DOCS_DATA / filename)
    if (DATA / "enrichment_report.json").exists():
        shutil.copy2(DATA / "enrichment_report.json", DOCS_DATA / "enrichment_report.json")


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
        "| Records with citation count / abstract | **{} / {}** |".format(summary["with_citation_count"], summary["with_abstract"]),
        "| Records with model info / code or project link | **{} / {}** |".format(summary["with_models"], summary["with_code_or_project"]),
        "| Manuscript snapshot | **{}** |".format(summary["snapshot"]),
        "| Metadata checked | **{}** |".format(summary.get("metadata_enriched_at") or "—"),
        "<!-- END GENERATED SUMMARY -->",
    ])
    content = readme_path.read_text(encoding="utf-8")
    updated = re.sub(r"<!-- BEGIN GENERATED SUMMARY -->.*?<!-- END GENERATED SUMMARY -->", block, content, flags=re.S)
    readme_path.write_text(updated, encoding="utf-8")


def update_readme_catalog(paper_document, assignments, summary):
    readme_path = ROOT / "README.md"
    if not readme_path.exists():
        return
    papers = sorted(paper_document["papers"], key=lambda paper: (paper["domain"], -paper["year"], paper["title"].lower()))
    blocks = ["<!-- BEGIN GENERATED CATALOG -->", "",
              "Citation counts are Semantic Scholar snapshots checked on {}. Model names are title/abstract mentions unless explicitly reviewed; model families may be inferred. Code/project links are included only when recorded or verified.".format(summary.get("metadata_enriched_at") or "an unrecorded date"), ""]
    for domain in ("ADS", "UAV", "Robotics", "Cross-domain"):
        group = [paper for paper in papers if paper["domain"] == domain]
        blocks.extend(["<details>", "<summary><strong>{} {} ({})</strong></summary>".format(DOMAIN_EMOJI[domain], DOMAIN_LABELS[domain], len(group)), ""])
        blocks.extend(catalog_table(group, assignments))
        blocks.extend(["", "</details>", ""])
    blocks.append("<!-- END GENERATED CATALOG -->")
    content = readme_path.read_text(encoding="utf-8")
    updated = re.sub(r"<!-- BEGIN GENERATED CATALOG -->.*?<!-- END GENERATED CATALOG -->", "\n".join(blocks), content, flags=re.S)
    readme_path.write_text(updated, encoding="utf-8")


def resource_table(rows, label):
    lines = ["| {} | Scope | Studies mentioning |".format(label), "|:---|:---|---:|"]
    for row in rows:
        name = "[{}]({})".format(row["name"], row["url"]) if row.get("url") else row["name"]
        lines.append("| {} | {} | {} |".format(name, row["scope"], row["usage"]))
    return lines


def update_readme_resources():
    readme_path = ROOT / "README.md"
    resources_path = DATA / "resources.json"
    if not readme_path.exists() or not resources_path.exists():
        return
    resources = json.loads(resources_path.read_text(encoding="utf-8"))
    blocks = ["<!-- BEGIN GENERATED RESOURCES -->", "",
              "Usage counts are case-sensitive title/abstract mentions across the curated catalog and are lower bounds; platforms with zero mentions are listed as community resources.", ""]
    blocks.extend(["### Simulation platforms", ""])
    blocks.extend(resource_table(resources["simulators"], "Platform"))
    blocks.extend(["", "### Datasets", ""])
    blocks.extend(resource_table(resources["datasets"], "Dataset"))
    blocks.extend(["", "### Model families", ""])
    blocks.extend(["| Family | Studies |", "|:---|---:|"])
    for row in resources["model_families"]:
        blocks.append("| {} | {} |".format(row["name"], row["usage"]))
    blocks.extend(["", "<!-- END GENERATED RESOURCES -->"])
    content = readme_path.read_text(encoding="utf-8")
    updated = re.sub(r"<!-- BEGIN GENERATED RESOURCES -->.*?<!-- END GENERATED RESOURCES -->", "\n".join(blocks), content, flags=re.S)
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
    update_readme_catalog(paper_document, assignments, summary)
    update_readme_resources()
    print("Built exports for {} studies and {} assignments.".format(summary["studies"], summary["assignments"]))


if __name__ == "__main__":
    main()
