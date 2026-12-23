#!/usr/bin/env python3

import json
import shutil
from collections import Counter, defaultdict
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
OUTPUT = ROOT / "assets" / "figures"

DOMAIN_ORDER = ["ADS", "UAV", "Robotics", "Cross-domain"]
DOMAIN_LABELS = {
    "ADS": "Autonomous driving",
    "UAV": "Uncrewed aerial vehicles",
    "Robotics": "Robotics",
    "Cross-domain": "Cross-domain",
}
DOMAIN_COLORS = {
    "ADS": "#0072B2",
    "UAV": "#E69F00",
    "Robotics": "#009E73",
    "Cross-domain": "#CC79A7",
}
INK = "#172726"
MUTED = "#647472"
GRID = "#DDE5E3"
TEAL = "#0F766E"
AMBER = "#B45309"

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["DejaVu Sans"],
    "font.size": 12,
    "axes.titlesize": 18,
    "axes.titleweight": "bold",
    "axes.labelsize": 12,
    "axes.edgecolor": "#9BA9A6",
    "axes.linewidth": 0.9,
    "axes.spines.right": False,
    "axes.spines.top": False,
    "xtick.color": MUTED,
    "ytick.color": MUTED,
    "text.color": INK,
    "axes.labelcolor": INK,
    "legend.frameon": False,
    "svg.fonttype": "none",
    "svg.hashsalt": "uas-testing-survey",
    "pdf.fonttype": 42,
    "savefig.facecolor": "white",
})


def load_data():
    papers = json.loads((DATA / "papers.json").read_text(encoding="utf-8"))["papers"]
    assignments = json.loads((DATA / "assignments.json").read_text(encoding="utf-8"))["assignments"]
    return papers, assignments


def save(fig, name):
    OUTPUT.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUTPUT / (name + ".png"), dpi=300, bbox_inches="tight", pad_inches=0.18)
    fig.savefig(OUTPUT / (name + ".svg"), bbox_inches="tight", pad_inches=0.18, metadata={"Date": None})
    fig.savefig(OUTPUT / (name + ".pdf"), bbox_inches="tight", pad_inches=0.18, metadata={"CreationDate": None})
    svg_path = OUTPUT / (name + ".svg")
    svg_path.write_text("\n".join(line.rstrip() for line in svg_path.read_text(encoding="utf-8").splitlines()) + "\n", encoding="utf-8")
    public_output = ROOT / "docs" / "assets" / "figures"
    public_output.mkdir(parents=True, exist_ok=True)
    for suffix in (".png", ".svg"):
        shutil.copy2(OUTPUT / (name + suffix), public_output / (name + suffix))
    plt.close(fig)


def source_note(fig, text):
    fig.text(0.01, 0.005, text, fontsize=8.5, color=MUTED, ha="left", va="bottom")


def publication_timeline(papers):
    years = list(range(min(p["year"] for p in papers), max(p["year"] for p in papers) + 1))
    counts = {domain: [0] * len(years) for domain in DOMAIN_ORDER}
    totals = Counter()
    for paper in papers:
        counts[paper["domain"]][paper["year"] - years[0]] += 1
        totals[paper["year"]] += 1
    cumulative = np.cumsum([totals[year] for year in years])

    fig, ax = plt.subplots(figsize=(12.8, 6.4))
    x = np.arange(len(years))
    bottom = np.zeros(len(years))
    for domain in DOMAIN_ORDER:
        values = np.array(counts[domain])
        ax.bar(x, values, 0.34, bottom=bottom, color=DOMAIN_COLORS[domain],
               label=DOMAIN_LABELS[domain], edgecolor="white", linewidth=0.8, zorder=3)
        bottom += values
    for index, total in enumerate(bottom):
        ax.text(index, total + 1.1, str(int(total)), ha="center", va="bottom",
                fontsize=12, fontweight="bold", color=INK)
    ax.set_xticks(x, years)
    ax.set_ylabel("Studies per year")
    ax.set_ylim(0, max(bottom) * 1.28)
    ax.set_xlim(-0.65, len(years) - 0.35)
    ax.grid(axis="y", color=GRID, linewidth=0.8, zorder=0)
    ax.set_axisbelow(True)
    ax.set_title("Research output has expanded rapidly since 2023", loc="left", pad=18, fontfamily="DejaVu Serif", fontsize=20)
    ax.text(0, 1.015, "Annual output by system domain, with cumulative catalog size",
            transform=ax.transAxes, fontsize=11, color=MUTED, va="bottom")

    ax2 = ax.twinx()
    ax2.plot(x, cumulative, color=INK, marker="o", markersize=5.5, linewidth=1.8,
             label="Cumulative studies", zorder=4)
    ax2.set_ylabel("Cumulative studies")
    ax2.set_ylim(0, len(papers) * 1.20)
    ax2.spines["right"].set_visible(True)
    ax2.spines["right"].set_color("#9BA9A6")

    handles1, labels1 = ax.get_legend_handles_labels()
    handles2, labels2 = ax2.get_legend_handles_labels()
    ax.legend(handles1 + handles2, labels1 + labels2, loc="upper left",
              bbox_to_anchor=(0, -0.10), ncol=3, fontsize=10, columnspacing=1.5)
    fig.subplots_adjust(bottom=0.25)
    source_note(fig, "Source: curated classification tables, snapshot 2026-12-11. Each study is counted once in its primary domain; 2026 reflects the manuscript snapshot, not a complete year.")
    save(fig, "publication-timeline")


def research_landscape(papers, assignments):
    rq1_titles = [
        "Test Scenario Generation",
        "Test Execution",
        "Fault Localization and Diagnosis",
        "Test Repair",
    ]
    rq2_titles = [
        "Prompt Engineering",
        "Fine-Tuning",
        "Retrieval-Augmented Generation",
        "Multi-Agent Collaboration",
        "Other Techniques",
    ]
    paper_sets = defaultdict(set)
    assignment_counts = Counter()
    for item in assignments:
        paper_sets[item["table_title"]].add(item["paper_id"])
        assignment_counts[item["table_title"]] += 1

    fig, axes = plt.subplots(1, 2, figsize=(14.6, 6.5), gridspec_kw={"width_ratios": [0.92, 1.08]})
    for ax, titles, color, heading, subtitle in [
        (axes[0], rq1_titles, TEAL, "RQ1 · Testing workflow", "Where large models enter the testing process"),
        (axes[1], rq2_titles, AMBER, "RQ2 · Model techniques", "How models are adapted, grounded, and coordinated"),
    ]:
        labels = [
            "Scenario generation" if title == "Test Scenario Generation" else
            "Fault localization & diagnosis" if title == "Fault Localization and Diagnosis" else
            "Retrieval-augmented generation" if title == "Retrieval-Augmented Generation" else
            "Multi-agent collaboration" if title == "Multi-Agent Collaboration" else
            title.replace("Test ", "Test ")
            for title in titles
        ]
        values = [len(paper_sets[title]) for title in titles]
        y = np.arange(len(titles))[::-1]
        ax.barh(y, values, color=color, height=0.54, alpha=0.92, zorder=3)
        for yi, value, title in zip(y, values, titles):
            ax.text(value + max(values) * 0.018, yi, f"{value} studies  ·  {assignment_counts[title]} labels",
                    va="center", fontsize=10.5, color=INK)
        ax.set_yticks(y, labels)
        ax.set_xlim(0, max(values) * 1.42)
        ax.set_xlabel("Distinct studies (multi-label classification)")
        ax.grid(axis="x", color=GRID, linewidth=0.8, zorder=0)
        ax.set_axisbelow(True)
        ax.set_title(heading, loc="left", pad=24, fontfamily="DejaVu Serif", fontsize=18)
        ax.text(0, 1.015, subtitle, transform=ax.transAxes, fontsize=10.5, color=MUTED, va="bottom")
        ax.tick_params(axis="y", length=0, labelsize=11)
    fig.suptitle("The research landscape at a glance", x=0.065, y=1.02,
                 ha="left", fontsize=22, fontweight="bold", fontfamily="DejaVu Serif")
    fig.subplots_adjust(wspace=0.55, top=0.80, bottom=0.16)
    source_note(fig, "Bars count distinct studies per family. Annotations also report category assignments; a study may occur in multiple families and subcategories.")
    save(fig, "research-landscape")


def domain_matrices(assignments):
    rq1_titles = ["Test Scenario Generation", "Test Execution", "Fault Localization and Diagnosis", "Test Repair"]
    rq2_titles = ["Prompt Engineering", "Fine-Tuning", "Retrieval-Augmented Generation", "Multi-Agent Collaboration", "Other Techniques"]
    domains = ["ADS", "UAV", "Robotics"]
    paper_sets = defaultdict(set)
    for item in assignments:
        if item["domain"] in domains:
            paper_sets[(item["domain"], item["table_title"])].add(item["paper_id"])

    fig, axes = plt.subplots(2, 1, figsize=(13.6, 8.7), gridspec_kw={"height_ratios": [1, 1.2]})
    configs = [
        (axes[0], rq1_titles, "RQ1 · Domain × testing activity", "Blues"),
        (axes[1], rq2_titles, "RQ2 · Domain × model technique", "YlOrBr"),
    ]
    for ax, titles, heading, cmap in configs:
        matrix = np.array([[len(paper_sets[(domain, title)]) for title in titles] for domain in domains])
        image = ax.imshow(matrix, cmap=cmap, aspect="auto", vmin=0, vmax=max(1, matrix.max()))
        for row in range(matrix.shape[0]):
            for col in range(matrix.shape[1]):
                value = matrix[row, col]
                image_norm = value / max(1, matrix.max())
                ax.text(col, row, str(value), ha="center", va="center",
                        color="white" if image_norm > 0.58 else INK,
                        fontsize=13, fontweight="bold")
        ax.set_xticks(np.arange(len(titles)), [
            "Scenario\ngeneration" if title == "Test Scenario Generation" else
            "Fault localization\n& diagnosis" if title == "Fault Localization and Diagnosis" else
            "Retrieval-augmented\ngeneration" if title == "Retrieval-Augmented Generation" else
            "Multi-agent\ncollaboration" if title == "Multi-Agent Collaboration" else
            title.replace("Test ", "Test ").replace("Prompt Engineering", "Prompt\nengineering").replace("Fine-Tuning", "Fine-tuning").replace("Other Techniques", "Other\ntechniques")
            for title in titles
        ])
        ax.set_yticks(np.arange(len(domains)), [DOMAIN_LABELS[d] for d in domains])
        ax.set_title(heading, loc="left", pad=12, fontsize=16, fontfamily="DejaVu Serif")
        ax.tick_params(length=0, labelsize=10.5)
        for spine in ax.spines.values():
            spine.set_visible(False)
        ax.set_xticks(np.arange(-.5, len(titles), 1), minor=True)
        ax.set_yticks(np.arange(-.5, len(domains), 1), minor=True)
        ax.grid(which="minor", color="white", linestyle="-", linewidth=2)
        ax.tick_params(which="minor", bottom=False, left=False)
        fig.colorbar(image, ax=ax, orientation="vertical", pad=0.018, fraction=0.025, label="Distinct studies")
    fig.subplots_adjust(hspace=0.46, top=0.93, bottom=0.09, right=0.90)
    source_note(fig, "Cells count distinct studies for each domain–family pair. Cross-domain studies contribute to each relevant domain; rows and columns are not additive to 135.")
    save(fig, "domain-rq-matrices")


def citation_landscape(papers):
    ranked = sorted([paper for paper in papers if paper.get("citation_count") is not None],
                    key=lambda paper: paper["citation_count"], reverse=True)[:15]
    if not ranked:
        return
    fig, ax = plt.subplots(figsize=(13.6, 7.2))
    labels = []
    for paper in ranked:
        title = paper["title"]
        labels.append(title if len(title) <= 72 else title[:71].rstrip() + "…")
    values = [paper["citation_count"] for paper in ranked]
    y = np.arange(len(ranked))[::-1]
    colors = [DOMAIN_COLORS[paper["domain"]] for paper in ranked]
    ax.barh(y, values, color=colors, height=0.58, alpha=0.92, zorder=3)
    for yi, value, paper in zip(y, values, ranked):
        ax.text(value + max(values) * 0.012, yi, f"{value}  ·  {paper['year']}",
                va="center", fontsize=10.5, color=INK)
    ax.set_yticks(y, labels)
    ax.set_xlim(0, max(values) * 1.22)
    ax.set_xlabel("Citations (Semantic Scholar snapshot)")
    ax.grid(axis="x", color=GRID, linewidth=0.8, zorder=0)
    ax.set_axisbelow(True)
    ax.tick_params(axis="y", length=0, labelsize=10.5)
    ax.set_title("The most-cited studies in the curated catalog", loc="left", pad=20,
                 fontfamily="DejaVu Serif", fontsize=20, fontweight="bold")
    handles = [plt.Rectangle((0, 0), 1, 1, color=DOMAIN_COLORS[domain]) for domain in DOMAIN_ORDER]
    ax.legend(handles, [DOMAIN_LABELS[domain] for domain in DOMAIN_ORDER],
              loc="upper left", bbox_to_anchor=(0, -0.08), ncol=4, fontsize=10, columnspacing=1.4)
    fig.subplots_adjust(bottom=0.18, left=0.42)
    source_note(fig, "Citation counts are Semantic Scholar snapshots and change over time. Bars show the top 15 studies with a recorded count; colors indicate primary domain.")
    save(fig, "citation-landscape")


def usage_bar(rows, title, xlabel, filename, color):
    rows = [row for row in rows if row["usage"] > 0]
    if not rows:
        return
    fig, ax = plt.subplots(figsize=(11.5, max(3.2, 0.42 * len(rows) + 1.6)))
    labels = [row["name"] for row in rows]
    values = [row["usage"] for row in rows]
    y = np.arange(len(rows))[::-1]
    ax.barh(y, values, color=color, height=0.56, alpha=0.92, zorder=3)
    for yi, value in zip(y, values):
        ax.text(value + max(values) * 0.015, yi, str(value), va="center", fontsize=11, color=INK)
    ax.set_yticks(y, labels)
    ax.set_xlim(0, max(values) * 1.18)
    ax.set_xlabel(xlabel)
    ax.grid(axis="x", color=GRID, linewidth=0.8, zorder=0)
    ax.set_axisbelow(True)
    ax.tick_params(axis="y", length=0, labelsize=11)
    ax.set_title(title, loc="left", pad=16, fontfamily="DejaVu Serif", fontsize=18, fontweight="bold")
    fig.subplots_adjust(left=0.24, bottom=0.16)
    source_note(fig, "Counts are case-sensitive title/abstract mentions across the curated catalog (lower bounds).")
    save(fig, filename)


def resource_figures():
    path = DATA / "resources.json"
    if not path.exists():
        return
    resources = json.loads(path.read_text(encoding="utf-8"))
    usage_bar(resources["simulators"], "Simulation platforms used by the curated studies",
              "Studies mentioning the platform", "simulator-usage", TEAL)
    usage_bar(resources["datasets"], "Datasets used by the curated studies",
              "Studies mentioning the dataset", "dataset-usage", "#0072B2")
    families = resources["model_families"]
    if families:
        fig, ax = plt.subplots(figsize=(10.5, 4.6))
        labels = [row["name"] for row in families]
        values = [row["usage"] for row in families]
        palette = ["#0072B2", "#009E73", "#E69F00", "#CC79A7", "#647472"]
        y = np.arange(len(families))[::-1]
        ax.barh(y, values, color=palette[:len(families)], height=0.56, alpha=0.92, zorder=3)
        for yi, value in zip(y, values):
            ax.text(value + max(values) * 0.012, yi, str(value), va="center", fontsize=11, color=INK)
        ax.set_yticks(y, labels)
        ax.set_xlim(0, max(values) * 1.16)
        ax.set_xlabel("Studies tagged with the model family")
        ax.grid(axis="x", color=GRID, linewidth=0.8, zorder=0)
        ax.set_axisbelow(True)
        ax.tick_params(axis="y", length=0, labelsize=11)
        ax.set_title("Model families across the curated catalog", loc="left", pad=16,
                     fontfamily="DejaVu Serif", fontsize=18, fontweight="bold")
        fig.subplots_adjust(left=0.24, bottom=0.18)
        source_note(fig, "Families are inferred from title/abstract or reference mapping; a study may carry several families.")
        save(fig, "model-families")


def main():
    papers, assignments = load_data()
    publication_timeline(papers)
    research_landscape(papers, assignments)
    domain_matrices(assignments)
    citation_landscape(papers)
    resource_figures()
    print("Generated publication timeline, research landscape, domain matrices, citation landscape, and resource figures in SVG, PNG, and PDF.")


if __name__ == "__main__":
    main()
