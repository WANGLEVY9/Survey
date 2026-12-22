#!/usr/bin/env python3
"""Convert the curated inventory workbook into the repository's canonical JSON data."""

import argparse
import json
import re
from collections import Counter
from pathlib import Path

import openpyxl

DOMAIN_SHEETS = ("自动驾驶 ADS", "无人机 UAV", "机器人 Robotics", "跨领域")
SNAPSHOT = "2026-12-11"
SOURCE_COMMIT = "7d6159d4ee"


def clean(value):
    if value is None:
        return ""
    return str(value).strip()


def link(cell, fallback=""):
    if cell.hyperlink and cell.hyperlink.target:
        return cell.hyperlink.target.strip()
    value = clean(cell.value)
    return value if value.startswith(("http://", "https://")) else fallback


def normalize_doi(value):
    doi = clean(value)
    doi = re.sub(r"^https?://(?:dx\.)?doi\.org/", "", doi, flags=re.I)
    doi = re.sub(r"^doi:\s*", "", doi, flags=re.I)
    return doi


def arxiv_id(*values):
    for value in values:
        match = re.search(r"(?:abs-|arXiv[.:]\s*|arxiv\.org/(?:abs|pdf)/)(\d{4}\.\d{4,5})(?:v\d+)?", clean(value), re.I)
        if match:
            return match.group(1)
    return ""


def rows_by_header(sheet):
    headers = [clean(cell.value) for cell in sheet[1]]
    for row in sheet.iter_rows(min_row=2):
        yield {headers[index]: cell for index, cell in enumerate(row) if index < len(headers)}


def read_metadata(workbook):
    records = {}
    for sheet_name in DOMAIN_SHEETS:
        sheet = workbook[sheet_name]
        for row in rows_by_header(sheet):
            paper_id = clean(row["清单 ID"].value)
            if not paper_id:
                continue
            title = clean(row["论文标题"].value)
            citation_key = clean(row["引用键"].value)
            doi = normalize_doi(row["DOI"].value)
            article_url = link(row["文章 / 资料页"])
            if not article_url and doi:
                article_url = "https://doi.org/" + doi
            arxiv = arxiv_id(citation_key, doi, article_url, link(row["PDF 链接"]))
            if not article_url and arxiv:
                article_url = "https://arxiv.org/abs/" + arxiv
            authors = [author.strip() for author in clean(row["作者"].value).split(" and ") if author.strip()]
            citation_number = clean(row["稿件引用号"].value).strip("[]")
            records[paper_id] = {
                "id": paper_id,
                "title": title,
                "year": int(row["年份"].value),
                "venue": clean(row["出处"].value),
                "authors": authors,
                "doi": doi,
                "arxiv": arxiv,
                "url": article_url,
                "pdf_url": link(row["PDF 链接"]),
                "access_status": clean(row["访问状态"].value),
                "domain": clean(row["领域"].value),
                "citation_key": citation_key,
                "citation_number": int(citation_number) if citation_number.isdigit() else None,
                "source_usage": clean(row["引用用途"].value),
                "table_numbers": [int(value.strip()) for value in clean(row["原表号"].value).split(",") if value.strip()],
                "source_lines": [int(value.strip()) for value in clean(row["正文 / 原表行号"].value).split(",") if value.strip()],
                "note": clean(row["备注"].value),
            }
    return records


def read_assignments(workbook):
    assignments = []
    for index, row in enumerate(rows_by_header(workbook["原表逐篇"]), start=1):
        paper_id = clean(row["清单 ID"].value)
        if not paper_id:
            continue
        category = clean(row["Category（原表层级）"].value)
        assignments.append({
            "id": "A{:04d}".format(index),
            "paper_id": paper_id,
            "rq": clean(row["RQ"].value),
            "table": int(row["表号"].value),
            "table_title": clean(row["原表标题"].value),
            "category": category,
            "category_path": [part.strip() for part in category.split("›") if part.strip()],
            "domain": clean(row["Domain（原表）"].value),
            "description": clean(row["Description"].value),
            "citation_key": clean(row["原表引用键"].value),
            "source_line": int(row["原表行号"].value),
        })
    return assignments


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("workbook", type=Path)
    parser.add_argument("--output", type=Path, default=Path(__file__).resolve().parents[1] / "data")
    args = parser.parse_args()

    workbook = openpyxl.load_workbook(args.workbook, data_only=True)
    papers = read_metadata(workbook)
    assignments = read_assignments(workbook)

    missing = sorted({item["paper_id"] for item in assignments} - set(papers))
    if missing:
        raise ValueError("Missing metadata for: " + ", ".join(missing))

    by_id = {paper_id: [] for paper_id in papers}
    for assignment in assignments:
        by_id[assignment["paper_id"]].append(assignment)

    catalog = []
    for paper_id in sorted(by_id, key=lambda value: int(value[1:])):
        paper_assignments = by_id[paper_id]
        if not paper_assignments:
            continue
        paper = papers[paper_id]
        paper["rqs"] = sorted({item["rq"] for item in paper_assignments})
        paper["domains"] = sorted({item["domain"] for item in paper_assignments})
        paper["table_numbers"] = sorted({item["table"] for item in paper_assignments})
        paper["assignment_count"] = len(paper_assignments)
        paper["record_status"] = "classified"
        catalog.append(paper)

    args.output.mkdir(parents=True, exist_ok=True)
    provenance = {
        "source": "TOSEM2026_论文清单双视图.xlsx",
        "manuscript_snapshot": SNAPSHOT,
        "manuscript_commit": SOURCE_COMMIT,
        "scope": "Unique papers in the ten RQ1/RQ2 classification tables",
        "manuscript_reported_total": 131,
        "catalog_total": len(catalog),
        "assignment_total": len(assignments),
        "reconciliation_note": "Manuscript §3.2 reports 131 studies; the ten classification tables contain 135 unique studies. The repository follows the table-level data and preserves this discrepancy for editorial reconciliation.",
    }
    (args.output / "papers.json").write_text(json.dumps({
        "schema_version": 1,
        "provenance": provenance,
        "papers": catalog,
    }, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (args.output / "assignments.json").write_text(json.dumps({
        "schema_version": 1,
        "provenance": provenance,
        "assignments": assignments,
    }, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print("Imported {} papers and {} assignments".format(len(catalog), len(assignments)))
    print("Domains:", dict(Counter(paper["domain"] for paper in catalog)))
    print("Years:", dict(sorted(Counter(paper["year"] for paper in catalog).items())))


if __name__ == "__main__":
    main()
