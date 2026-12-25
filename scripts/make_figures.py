#!/usr/bin/env python3
"""Generate publication-grade multi-dimensional statistical figures (SVG, PDF, 300-dpi PNG)."""

import json
import shutil
import sys
from collections import Counter, defaultdict
from pathlib import Path

import matplotlib.patches as mpatches
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.ticker import MaxNLocator

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.build import short_venue

DATA = ROOT / "data"
OUTPUT = ROOT / "assets" / "figures"

DOMAIN_ORDER = ["ADS", "UAV", "Robotics", "Cross-domain"]
DOMAIN_LABELS = {
    "ADS": "Autonomous driving (ADS)",
    "UAV": "Uncrewed aerial (UAV)",
    "Robotics": "Robotics",
    "Cross-domain": "Cross-domain",
}
DOMAIN_COLORS = {
    "ADS": "#0B6E99",
    "UAV": "#D97706",
    "Robotics": "#0D8A72",
    "Cross-domain": "#9A4C80",
}
FAMILY_ORDER = ["LLM", "VLM", "MLLM", "Diffusion Model", "World Model"]
FAMILY_COLORS = {
    "LLM": "#0B6E99",
    "VLM": "#D97706",
    "MLLM": "#A84E18",
    "Diffusion Model": "#6347A6",
    "World Model": "#0D8A72",
}

INK = "#132423"
INK_2 = "#415654"
MUTED = "#687D7A"
GRID = "#E1EAE8"
SURFACE = "#FAFDFC"
BORDER = "#D6E1DF"
TEAL = "#0F766E"
AMBER = "#C86D1F"
VIOLET = "#6347A6"

CMAP_TEAL = LinearSegmentedColormap.from_list("editorial_teal", ["#F2F8F7", "#BCE3DC", "#4BA397", "#0F766E", "#084743"])
CMAP_VIOLET = LinearSegmentedColormap.from_list("editorial_violet", ["#F5F2FB", "#D6CBF0", "#8D73C9", "#5C3FA3", "#38236B"])

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["DejaVu Sans"],
    "font.size": 11,
    "axes.titlesize": 16,
    "axes.titleweight": "bold",
    "axes.labelsize": 11.5,
    "axes.edgecolor": "#B5C5C2",
    "axes.linewidth": 0.9,
    "axes.facecolor": "#FFFFFF",
    "figure.facecolor": SURFACE,
    "axes.spines.right": False,
    "axes.spines.top": False,
    "xtick.color": INK_2,
    "ytick.color": INK,
    "text.color": INK,
    "axes.labelcolor": INK_2,
    "legend.frameon": False,
    "svg.fonttype": "none",
    "svg.hashsalt": "uas-testing-survey",
    "pdf.fonttype": 42,
    "savefig.facecolor": SURFACE,
})


def load_data():
    papers = json.loads((DATA / "papers.json").read_text(encoding="utf-8"))["papers"]
    assignments = json.loads((DATA / "assignments.json").read_text(encoding="utf-8"))["assignments"]
    return papers, assignments


def add_editorial_frame(fig, kicker, title, subtitle):
    """Draw a subtle rounded border and editorial header on the figure canvas."""
    frame = mpatches.FancyBboxPatch(
        (0.006, 0.008), 0.988, 0.984,
        boxstyle="round,pad=0.004,rounding_size=0.018",
        transform=fig.transFigure,
        facecolor="none", edgecolor=BORDER, linewidth=1.4, zorder=10, clip_on=False,
    )
    fig.add_artist(frame)
    dot = mpatches.FancyBboxPatch(
        (0.032, 0.946), 0.007, 0.012,
        boxstyle="round,pad=0.001,rounding_size=0.003",
        transform=fig.transFigure,
        facecolor=TEAL, edgecolor="none", zorder=11, clip_on=False,
    )
    fig.add_artist(dot)
    fig.text(0.045, 0.952, kicker.upper(), fontsize=8.8, fontweight="bold", color=TEAL, va="center", ha="left")
    fig.text(0.032, 0.908, title, fontsize=19, fontweight="bold", fontfamily="DejaVu Serif", color=INK, va="center", ha="left")
    fig.text(0.032, 0.870, subtitle, fontsize=10.5, color=MUTED, va="center", ha="left")


def source_note(fig, text):
    fig.text(0.032, 0.024, text, fontsize=8.8, color=MUTED, ha="left", va="bottom")


def save(fig, name):
    OUTPUT.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUTPUT / (name + ".png"), dpi=300, facecolor=SURFACE)
    fig.savefig(OUTPUT / (name + ".svg"), facecolor=SURFACE, metadata={"Date": None})
    fig.savefig(OUTPUT / (name + ".pdf"), facecolor=SURFACE, metadata={"CreationDate": None})
    svg_path = OUTPUT / (name + ".svg")
    svg_path.write_text("\n".join(line.rstrip() for line in svg_path.read_text(encoding="utf-8").splitlines()) + "\n", encoding="utf-8")
    public_output = ROOT / "docs" / "assets" / "figures"
    public_output.mkdir(parents=True, exist_ok=True)
    for suffix in (".png", ".svg", ".pdf"):
        shutil.copy2(OUTPUT / (name + suffix), public_output / (name + suffix))
    plt.close(fig)


def publication_timeline(papers):
    years = list(range(min(p["year"] for p in papers), max(p["year"] for p in papers) + 1))
    counts = {domain: [0] * len(years) for domain in DOMAIN_ORDER}
    fam_counts = {fam: [0] * len(years) for fam in FAMILY_ORDER}
    totals = Counter()
    for paper in papers:
        yi = paper["year"] - years[0]
        counts[paper["domain"]][yi] += 1
        totals[paper["year"]] += 1
        for fam in paper.get("model_families", []):
            if fam in fam_counts:
                fam_counts[fam][yi] += 1
    cumulative = np.cumsum([totals[year] for year in years])

    fig, (ax, ax_fam) = plt.subplots(1, 2, figsize=(15.0, 6.8), gridspec_kw={"width_ratios": [1.35, 1.0]})
    add_editorial_frame(
        fig,
        "Publication Velocity & Modality Shift · 2022–2026",
        "Research output has expanded rapidly since 2023",
        "Left: annual study output by system domain and cumulative corpus growth. Right: model-family tag volume by publication year.",
    )

    x = np.arange(len(years))
    bottom = np.zeros(len(years))
    for domain in DOMAIN_ORDER:
        values = np.array(counts[domain])
        bars = ax.bar(
            x, values, 0.48, bottom=bottom, color=DOMAIN_COLORS[domain],
            label=DOMAIN_LABELS[domain], edgecolor="#FFFFFF", linewidth=1.1, zorder=3,
        )
        for idx, val in enumerate(values):
            if val >= 6:
                ax.text(idx, bottom[idx] + val / 2, str(int(val)), ha="center", va="center",
                        fontsize=9.2, fontweight="bold", color="#FFFFFF", zorder=4)
        bottom += values

    for index, total in enumerate(bottom):
        ax.text(index, total + 1.4, str(int(total)), ha="center", va="bottom",
                fontsize=11.5, fontweight="bold", color=INK)
        if years[index] == 2026:
            ax.text(index, total + 5.6, "(snapshot)", ha="center", va="bottom",
                    fontsize=8.5, color=MUTED, style="italic")

    ax.set_xticks(x, years)
    ax.set_ylabel("Curated studies per year", fontweight="bold")
    ax.set_ylim(0, max(bottom) * 1.30)
    ax.set_xlim(-0.58, len(years) - 0.42)
    ax.yaxis.set_major_locator(MaxNLocator(integer=True))
    ax.grid(axis="y", color=GRID, linewidth=0.9, zorder=0)
    ax.set_axisbelow(True)
    ax.set_title("A · Annual Output & Cumulative Atlas Size", loc="left", pad=12, fontsize=13.5, fontfamily="DejaVu Serif")

    ax2 = ax.twinx()
    ax2.plot(x, cumulative, color="#132423", marker="o", markersize=6.5, markerfacecolor="#FFFFFF",
             markeredgewidth=2.2, linewidth=2.2, label="Cumulative studies", zorder=5)
    for idx, cval in enumerate(cumulative):
        if idx == len(cumulative) - 1:
            ax2.annotate(f"Total = {int(cval)}", (idx, cval), textcoords="offset points", xytext=(-36, 10),
                         fontsize=9.2, fontweight="bold", color=INK)
    ax2.set_ylabel("Cumulative studies", fontweight="bold", color=INK)
    ax2.set_ylim(0, len(papers) * 1.22)
    ax2.yaxis.set_major_locator(MaxNLocator(integer=True))
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(True)
    ax2.spines["right"].set_color("#B5C5C2")

    h1, l1 = ax.get_legend_handles_labels()
    h2, l2 = ax2.get_legend_handles_labels()
    ax.legend(h1 + h2, l1 + l2, loc="upper left", bbox_to_anchor=(0.0, -0.13), ncol=3, fontsize=9.2, columnspacing=1.2)

    # Panel B: Model-family expansion over time
    f_bottom = np.zeros(len(years))
    for fam in FAMILY_ORDER:
        fvals = np.array(fam_counts[fam])
        ax_fam.bar(x, fvals, 0.48, bottom=f_bottom, color=FAMILY_COLORS[fam],
                   label=fam.replace("Diffusion Model", "Diffusion").replace("World Model", "World"),
                   edgecolor="#FFFFFF", linewidth=1.0, zorder=3)
        f_bottom += fvals
    for idx, tot in enumerate(f_bottom):
        if tot > 0:
            non_llm = tot - fam_counts["LLM"][idx]
            if non_llm > 0:
                pct = int(round(100 * non_llm / tot))
                ax_fam.text(idx, tot + 1.2, f"{pct}% non-LLM", ha="center", va="bottom",
                            fontsize=8.5, fontweight="bold", color=VIOLET)
    ax_fam.set_xticks(x, years)
    ax_fam.set_ylabel("Model-family tags across studies", fontweight="bold")
    ax_fam.set_ylim(0, max(f_bottom) * 1.26)
    ax_fam.set_xlim(-0.58, len(years) - 0.42)
    ax_fam.yaxis.set_major_locator(MaxNLocator(integer=True))
    ax_fam.grid(axis="y", color=GRID, linewidth=0.9, zorder=0)
    ax_fam.set_axisbelow(True)
    ax_fam.set_title("B · Expansion Beyond Text-Only LLMs", loc="left", pad=12, fontsize=13.5, fontfamily="DejaVu Serif")
    ax_fam.legend(loc="upper left", bbox_to_anchor=(0.0, -0.13), ncol=3, fontsize=9.2, columnspacing=1.2)

    fig.subplots_adjust(left=0.06, right=0.95, top=0.77, bottom=0.23, wspace=0.28)
    source_note(fig, "Source: curated classification tables (snapshot 2026-12-11, N=135). Panel A counts each study once in its primary domain; Panel B counts multi-family tags.")
    save(fig, "publication-timeline")


def research_landscape(papers, assignments):
    paper_domain = {p["id"]: p["domain"] for p in papers}
    rq1_titles = [
        "Test Scenario Generation",
        "Test Execution",
        "Fault Localization and Diagnosis",
        "Test Repair",
    ]
    rq2_titles = [
        "Prompt Engineering",
        "Other Techniques",
        "Retrieval-Augmented Generation",
        "Multi-Agent Collaboration",
        "Fine-Tuning",
    ]
    paper_sets = defaultdict(set)
    dom_paper_sets = defaultdict(lambda: defaultdict(set))
    assignment_counts = Counter()
    for item in assignments:
        tt = item["table_title"]
        pid = item["paper_id"]
        paper_sets[tt].add(pid)
        dom_paper_sets[tt][paper_domain[pid]].add(pid)
        assignment_counts[tt] += 1

    fig, axes = plt.subplots(1, 2, figsize=(15.6, 6.9), gridspec_kw={"width_ratios": [0.96, 1.04]})
    add_editorial_frame(
        fig,
        "Multi-Label Classification Landscape · RQ1 & RQ2",
        "The research landscape at a glance",
        "Solid domain-stacked bars show distinct studies per family; pale extension tracks show total multi-label category assignments.",
    )

    label_map = {
        "Test Scenario Generation": "Scenario generation",
        "Test Execution": "Test execution",
        "Fault Localization and Diagnosis": "Fault localization\n& diagnosis",
        "Test Repair": "Test & system repair",
        "Prompt Engineering": "Prompt engineering",
        "Fine-Tuning": "Fine-tuning",
        "Retrieval-Augmented Generation": "Retrieval-augmented\ngeneration (RAG)",
        "Multi-Agent Collaboration": "Multi-agent\ncollaboration",
        "Other Techniques": "Tool, symbolic &\nother techniques",
    }

    for ax, titles, heading in [
        (axes[0], rq1_titles, "A · RQ1 Testing Workflow Stages"),
        (axes[1], rq2_titles, "B · RQ2 Model Adaptation & Grounding"),
    ]:
        labels = [label_map[t] for t in titles]
        distinct_vals = [len(paper_sets[t]) for t in titles]
        assign_vals = [assignment_counts[t] for t in titles]
        y = np.arange(len(titles))[::-1]

        # Pale track for total category assignments
        ax.barh(y, assign_vals, color="#E4ECEA", height=0.56, edgecolor="#CBDAD7", linewidth=0.8, zorder=2,
                label="Total subcategory labels")
        # Foreground stacked bar by primary domain summing to distinct studies
        left = np.zeros(len(titles))
        for dom in DOMAIN_ORDER:
            dvals = np.array([len(dom_paper_sets[t][dom]) for t in titles])
            ax.barh(y, dvals, left=left, height=0.56, color=DOMAIN_COLORS[dom], edgecolor="#FFFFFF", linewidth=0.8, zorder=3,
                    label=DOMAIN_LABELS[dom])
            left += dvals

        xmax = max(assign_vals)
        for yi, val, aval in zip(y, distinct_vals, assign_vals):
            ax.text(aval + xmax * 0.02, yi, f"{val} studies  ·  {aval} labels",
                    va="center", fontsize=9.8, fontweight="bold", color=INK)

        ax.set_yticks(y, labels)
        ax.set_xlim(0, xmax * 1.44)
        ax.xaxis.set_major_locator(MaxNLocator(integer=True))
        ax.set_xlabel("Distinct studies (stacked) vs. total category labels (track)", fontweight="bold")
        ax.grid(axis="x", color=GRID, linewidth=0.8, zorder=0)
        ax.set_axisbelow(True)
        ax.set_title(heading, loc="left", pad=12, fontfamily="DejaVu Serif", fontsize=13.5)
        ax.tick_params(axis="y", length=0, labelsize=10.2)

    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="lower center", bbox_to_anchor=(0.5, 0.065), ncol=5, fontsize=9.3, columnspacing=1.3)
    fig.subplots_adjust(left=0.14, right=0.97, top=0.77, bottom=0.20, wspace=0.44)
    source_note(fig, "Bars count distinct studies per family (split by primary domain). Extension tracks show total subcategory assignments across Tables 1–9.")
    save(fig, "research-landscape")


def domain_matrices(assignments):
    rq1_titles = ["Test Scenario Generation", "Test Execution", "Fault Localization and Diagnosis", "Test Repair"]
    rq2_titles = ["Prompt Engineering", "Fine-Tuning", "Retrieval-Augmented Generation", "Multi-Agent Collaboration", "Other Techniques"]
    domains = ["ADS", "UAV", "Robotics"]
    domain_totals = {"ADS": 92, "UAV": 15, "Robotics": 30}  # incl. cross-domain papers assigned to domain
    dom_distinct = defaultdict(set)
    paper_sets = defaultdict(set)
    for item in assignments:
        if item["domain"] in domains:
            dom_distinct[item["domain"]].add(item["paper_id"])
            paper_sets[(item["domain"], item["table_title"])].add(item["paper_id"])
    for d in domains:
        domain_totals[d] = max(1, len(dom_distinct[d]))

    fig, axes = plt.subplots(2, 1, figsize=(14.2, 9.7), gridspec_kw={"height_ratios": [1.0, 1.08]})
    add_editorial_frame(
        fig,
        "Cross-Tabulated Coverage Matrices · Domain × RQ Families",
        "Domain concentration and methodological white spaces",
        "Cells report distinct studies for each domain–family pair alongside share of all studies assigned to that domain.",
    )

    xtick_map = {
        "Test Scenario Generation": "Scenario\nGeneration",
        "Test Execution": "Test\nExecution",
        "Fault Localization and Diagnosis": "Fault Localization\n& Diagnosis",
        "Test Repair": "Test & System\nRepair",
        "Prompt Engineering": "Prompt\nEngineering",
        "Fine-Tuning": "Fine-Tuning\n(LoRA / Full)",
        "Retrieval-Augmented Generation": "Retrieval-Augmented\nGeneration (RAG)",
        "Multi-Agent Collaboration": "Multi-Agent\nCollaboration",
        "Other Techniques": "Tool, Symbolic &\nOther Techniques",
    }

    configs = [
        (axes[0], rq1_titles, "A · RQ1 Domain × Testing Workflow Activity", CMAP_TEAL),
        (axes[1], rq2_titles, "B · RQ2 Domain × Model Adaptation Technique", CMAP_VIOLET),
    ]
    for ax, titles, heading, cmap in configs:
        matrix = np.array([[len(paper_sets[(domain, title)]) for title in titles] for domain in domains])
        image = ax.imshow(matrix, cmap=cmap, aspect="auto", vmin=0, vmax=max(1, matrix.max()))
        for row in range(matrix.shape[0]):
            dom = domains[row]
            denom = domain_totals[dom]
            for col in range(matrix.shape[1]):
                value = int(matrix[row, col])
                norm = value / max(1, matrix.max())
                fg = "#FFFFFF" if norm > 0.52 else INK
                sub_fg = "#E6F4F1" if norm > 0.52 else MUTED
                pct = int(round(100 * value / denom))
                ax.text(col, row - 0.10, str(value), ha="center", va="center",
                        color=fg, fontsize=13.5, fontweight="bold")
                ax.text(col, row + 0.22, f"{pct}% of {dom}", ha="center", va="center",
                        color=sub_fg, fontsize=8.8, fontweight="bold")

        col_sums = [len({pid for d in domains for pid in paper_sets[(d, t)]}) for t in titles]
        ax.set_xticks(np.arange(len(titles)), [f"{xtick_map[t]}\n(n={cs})" for t, cs in zip(titles, col_sums)])
        ax.set_yticks(np.arange(len(domains)), [f"{DOMAIN_LABELS[d]}\n(N={domain_totals[d]})" for d in domains])
        ax.set_title(heading, loc="left", pad=10, fontsize=13.5, fontfamily="DejaVu Serif")
        ax.tick_params(length=0, labelsize=10)
        for spine in ax.spines.values():
            spine.set_visible(False)
        ax.set_xticks(np.arange(-0.5, len(titles), 1), minor=True)
        ax.set_yticks(np.arange(-0.5, len(domains), 1), minor=True)
        ax.grid(which="minor", color=SURFACE, linestyle="-", linewidth=3.0)
        ax.tick_params(which="minor", bottom=False, left=False)
        cbar = fig.colorbar(image, ax=ax, orientation="vertical", pad=0.018, fraction=0.024)
        cbar.set_label("Distinct studies", fontweight="bold")
        cbar.outline.set_edgecolor(BORDER)

    fig.subplots_adjust(left=0.18, right=0.91, top=0.80, bottom=0.135, hspace=0.50)
    source_note(fig, "Cells count distinct studies per domain–family pair. Cross-domain records contribute to each assigned domain; percentages use domain-assigned study totals.")
    save(fig, "domain-rq-matrices")


def citation_landscape(papers):
    ranked = sorted(
        [paper for paper in papers if paper.get("citation_count") is not None],
        key=lambda paper: paper["citation_count"], reverse=True,
    )[:15]
    if not ranked:
        return
    fig, ax = plt.subplots(figsize=(14.6, 7.8))
    add_editorial_frame(
        fig,
        "Bibliometric Impact Snapshot · Semantic Scholar",
        "The most-cited studies in the curated catalog",
        "Top 15 cited studies colored by primary unmanned domain, annotated with publication venue and snapshot citation count.",
    )
    labels = []
    for paper in ranked:
        title = paper["title"]
        short_t = title if len(title) <= 58 else title[:57].rstrip() + "…"
        ven = short_venue(paper)
        labels.append(f"{short_t}  [{ven}]")
    values = [paper["citation_count"] for paper in ranked]
    y = np.arange(len(ranked))[::-1]
    colors = [DOMAIN_COLORS[paper["domain"]] for paper in ranked]

    # Subtle full-width guide tracks
    xmax = max(values) * 1.20
    ax.barh(y, [xmax * 0.96] * len(ranked), color="#F1F6F5", height=0.62, zorder=1)
    ax.barh(y, values, color=colors, height=0.62, edgecolor="#FFFFFF", linewidth=0.9, zorder=3)
    for yi, value, paper in zip(y, values, ranked):
        ax.text(value + max(values) * 0.012, yi, f"{value}  ·  {paper['year']}",
                va="center", fontsize=10, fontweight="bold", color=INK)

    ax.set_yticks(y, labels)
    ax.set_xlim(0, xmax)
    ax.xaxis.set_major_locator(MaxNLocator(integer=True))
    ax.set_xlabel("Citations (Semantic Scholar snapshot)", fontweight="bold")
    ax.grid(axis="x", color=GRID, linewidth=0.8, zorder=2)
    ax.set_axisbelow(True)
    ax.tick_params(axis="y", length=0, labelsize=9.8)

    handles = [mpatches.Patch(color=DOMAIN_COLORS[d], label=DOMAIN_LABELS[d]) for d in DOMAIN_ORDER]
    ax.legend(handles=handles, loc="upper left", bbox_to_anchor=(0.0, -0.09), ncol=4, fontsize=9.6, columnspacing=1.4)
    fig.subplots_adjust(left=0.45, right=0.96, top=0.80, bottom=0.16)
    source_note(fig, "Citation counts are Semantic Scholar snapshots (checked 2026-12-23) and evolve continuously; bracketed tags denote normalized publication venues.")
    save(fig, "citation-landscape")


def stacked_resource_bar(rows, kicker, title, subtitle, xlabel, filename):
    rows = [row for row in rows if row["usage"] > 0]
    if not rows:
        return
    fig_h = max(4.8, 0.36 * len(rows) + 2.3)
    fig, ax = plt.subplots(figsize=(13.2, fig_h))
    add_editorial_frame(fig, kicker, title, subtitle)

    labels = [row["name"] for row in rows]
    totals = [row["usage"] for row in rows]
    y = np.arange(len(rows))[::-1]
    left = np.zeros(len(rows))
    for dom in DOMAIN_ORDER:
        vals = np.array([row.get("by_domain", {}).get(dom, 0) for row in rows])
        if vals.sum() > 0:
            ax.barh(y, vals, left=left, height=0.60, color=DOMAIN_COLORS[dom],
                    edgecolor="#FFFFFF", linewidth=0.8, label=DOMAIN_LABELS[dom], zorder=3)
            left += vals

    # Fallback if by_domain was not populated
    if left.sum() == 0:
        ax.barh(y, totals, height=0.60, color=TEAL, zorder=3)

    xmax = max(totals)
    for yi, total, row in zip(y, totals, rows):
        fams = [f.replace("Diffusion Model", "DM").replace("World Model", "WM")
                for f in row.get("by_model_family", {}) if f != "Unspecified"]
        fam_tag = f"  ({', '.join(fams[:3])})" if fams else ""
        ax.text(total + xmax * 0.016, yi, f"{total}{fam_tag}", va="center", fontsize=9.8, fontweight="bold", color=INK)

    ax.set_yticks(y, labels)
    ax.set_xlim(0, xmax * 1.28)
    ax.xaxis.set_major_locator(MaxNLocator(integer=True))
    ax.set_xlabel(xlabel, fontweight="bold")
    ax.grid(axis="x", color=GRID, linewidth=0.8, zorder=0)
    ax.set_axisbelow(True)
    ax.tick_params(axis="y", length=0, labelsize=10.2)
    ax.legend(loc="lower right", frameon=True, facecolor="#FFFFFF", edgecolor=BORDER, fontsize=9.5)

    top_pos = 0.80 if fig_h >= 6.5 else 0.75
    bot_pos = 0.12 if fig_h >= 6.5 else 0.18
    fig.subplots_adjust(left=0.20, right=0.96, top=top_pos, bottom=bot_pos)
    source_note(fig, "Counts are exact case-sensitive title/abstract proper-noun mentions across the 135-paper catalog (lower bounds); parenthetical tags list model families.")
    save(fig, filename)


def resource_figures():
    path = DATA / "resources.json"
    if not path.exists():
        return
    resources = json.loads(path.read_text(encoding="utf-8"))
    stacked_resource_bar(
        resources["simulators"],
        "Simulation & Autopilot Ecosystem · Tri-Domain Corpus Mentions",
        "Simulation platforms & testing stacks across the corpus",
        "Case-sensitive title/abstract mentions across ADS simulators, UAV autopilot/SITL stacks, and embodied robotics testbeds.",
        "Studies mentioning the platform (integer count)",
        "simulator-usage",
    )
    stacked_resource_bar(
        resources["datasets"],
        "Datasets & Crash/Failure Benchmarks · Corpus Mentions",
        "Datasets & failure benchmarks used by curated studies",
        "Case-sensitive title/abstract mentions spanning real-world crash archives, driving perception logs, and robotic failure suites.",
        "Studies mentioning the dataset (integer count)",
        "dataset-usage",
    )

    families = resources["model_families"]
    if families:
        fig, ax = plt.subplots(figsize=(12.8, 5.4))
        add_editorial_frame(
            fig,
            "Foundation Model Taxonomy · Domain Breakdown",
            "Model families across the curated catalog",
            "Distribution of foundation-model families across 135 curated studies, stacked by primary unmanned system domain.",
        )
        labels = [row["name"] for row in families]
        totals = [row["usage"] for row in families]
        y = np.arange(len(families))[::-1]
        left = np.zeros(len(families))
        for dom in DOMAIN_ORDER:
            vals = np.array([row.get("by_domain", {}).get(dom, 0) for row in families])
            if vals.sum() > 0:
                ax.barh(y, vals, left=left, height=0.56, color=DOMAIN_COLORS[dom],
                        edgecolor="#FFFFFF", linewidth=0.9, label=DOMAIN_LABELS[dom], zorder=3)
                left += vals
        if left.sum() == 0:
            ax.barh(y, totals, height=0.56, color=TEAL, zorder=3)

        xmax = max(totals)
        for yi, value in zip(y, totals):
            pct = int(round(100 * value / 135))
            ax.text(value + xmax * 0.015, yi, f"{value} studies  ({pct}%)", va="center", fontsize=10.2, fontweight="bold", color=INK)

        ax.set_yticks(y, labels)
        ax.set_xlim(0, xmax * 1.25)
        ax.xaxis.set_major_locator(MaxNLocator(integer=True))
        ax.set_xlabel("Studies tagged with the model family", fontweight="bold")
        ax.grid(axis="x", color=GRID, linewidth=0.8, zorder=0)
        ax.set_axisbelow(True)
        ax.tick_params(axis="y", length=0, labelsize=10.8)
        ax.legend(loc="lower right", frameon=True, facecolor="#FFFFFF", edgecolor=BORDER, fontsize=9.5)
        fig.subplots_adjust(left=0.18, right=0.96, top=0.75, bottom=0.18)
        source_note(fig, "Families are extracted from titles, abstracts, and reference mappings across N=135 studies; multi-family studies appear in each applicable row.")
        save(fig, "model-families")


def rq3_reliability_figure():
    """Manuscript Section 6 (RQ3) synthesis: Fundamental Capabilities x Domain + Testing Granularity x Domain."""
    caps = ["Reasoning", "Memorization", "Tool & Env.\nInteraction", "Generalization", "Diversification"]
    # Manuscript §6.1 verified values (in order Memorization=22/11/3, Reasoning=35/11/6, Generalization=12/7/2, Diversification=9/6/1, Tool=19/10/7)
    cap_data = {
        "ADS": [35, 22, 19, 12, 9],
        "UAV": [11, 11, 10, 7, 6],
        "Robotics": [6, 3, 7, 2, 1],
    }
    levels = ["System-Level\n(Integrated Mission)", "Module-Level\n(Component / Subsystem)", "Function-Level\n(Unit / Sub-Function)"]
    lvl_data = {
        "ADS": [28, 9, 3],
        "UAV": [10, 5, 1],
        "Robotics": [10, 6, 3],
    }

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15.2, 6.6), gridspec_kw={"width_ratios": [1.18, 1.0]})
    add_editorial_frame(
        fig,
        "Manuscript Section 6 Synthesis · RQ3 Capabilities & Testing Granularity",
        "How large-model capabilities and testing depth vary across domains",
        "Left: 161 capability-usage instances across 5 fundamental abilities (§6.1). Right: 75 level-labeled studies across 3 SUT granularities (§6.2).",
    )

    # Panel A: Capabilities stacked horizontal bars + domain breakdown
    y1 = np.arange(len(caps))[::-1]
    left = np.zeros(len(caps))
    for dom in ("ADS", "UAV", "Robotics"):
        vals = np.array(cap_data[dom])
        ax1.barh(y1, vals, left=left, height=0.56, color=DOMAIN_COLORS[dom],
                 edgecolor="#FFFFFF", linewidth=1.0, label=DOMAIN_LABELS[dom], zorder=3)
        for yi, v, l0 in zip(y1, vals, left):
            if v >= 6:
                ax1.text(l0 + v / 2, yi, str(int(v)), ha="center", va="center",
                         fontsize=9.2, fontweight="bold", color="#FFFFFF", zorder=4)
        left += vals

    for yi, tot in zip(y1, left):
        pct = int(round(100 * tot / 161))
        ax1.text(tot + 1.1, yi, f"{int(tot)}  ({pct}%)", va="center", fontsize=10, fontweight="bold", color=INK)

    ax1.set_yticks(y1, caps)
    ax1.set_xlim(0, 64)
    ax1.xaxis.set_major_locator(MaxNLocator(integer=True))
    ax1.set_xlabel("Capability usage instances (n = 161 total)", fontweight="bold")
    ax1.grid(axis="x", color=GRID, linewidth=0.8, zorder=0)
    ax1.set_axisbelow(True)
    ax1.tick_params(axis="y", length=0, labelsize=10.2)
    ax1.set_title("A · Fundamental Capabilities Exercised (§6.1)", loc="left", pad=12, fontsize=13.5, fontfamily="DejaVu Serif")

    # Panel B: Granularity grouped/stacked horizontal comparison with share annotations
    y2 = np.arange(len(levels))[::-1]
    left2 = np.zeros(len(levels))
    for dom in ("ADS", "UAV", "Robotics"):
        vals = np.array(lvl_data[dom])
        ax2.barh(y2, vals, left=left2, height=0.52, color=DOMAIN_COLORS[dom],
                 edgecolor="#FFFFFF", linewidth=1.0, label=DOMAIN_LABELS[dom], zorder=3)
        for yi, v, l0 in zip(y2, vals, left2):
            if v >= 4:
                ax2.text(l0 + v / 2, yi, str(int(v)), ha="center", va="center",
                         fontsize=9.5, fontweight="bold", color="#FFFFFF", zorder=4)
        left2 += vals

    for yi, tot in zip(y2, left2):
        pct = int(round(100 * tot / 75))
        ax2.text(tot + 1.0, yi, f"{int(tot)} studies  ({pct}%)", va="center", fontsize=10, fontweight="bold", color=INK)

    ax2.set_yticks(y2, levels)
    ax2.set_xlim(0, 62)
    ax2.xaxis.set_major_locator(MaxNLocator(integer=True))
    ax2.set_xlabel("Level-classified studies (n = 75 total)", fontweight="bold")
    ax2.grid(axis="x", color=GRID, linewidth=0.8, zorder=0)
    ax2.set_axisbelow(True)
    ax2.tick_params(axis="y", length=0, labelsize=10.2)
    ax2.set_title("B · SUT Testing Granularity Distribution (§6.2)", loc="left", pad=12, fontsize=13.5, fontfamily="DejaVu Serif")

    handles, labels = ax1.get_legend_handles_labels()
    fig.legend(handles, labels, loc="lower center", bbox_to_anchor=(0.5, 0.068), ncol=3, fontsize=9.8, columnspacing=1.8)
    fig.subplots_adjust(left=0.13, right=0.96, top=0.76, bottom=0.20, wspace=0.38)
    source_note(fig, "Source: Manuscript §6.1–6.2 aggregate RQ3 distributions (ADS n=97/40, UAV n=45/16, Robotics n=19/19). Separate denominator from the 135-paper classification tables.")
    save(fig, "rq3-reliability")


def main():
    papers, assignments = load_data()
    publication_timeline(papers)
    research_landscape(papers, assignments)
    domain_matrices(assignments)
    citation_landscape(papers)
    resource_figures()
    rq3_reliability_figure()
    print("Generated 8 multi-dimensional data figures in SVG, PNG, and PDF.")


if __name__ == "__main__":
    main()
