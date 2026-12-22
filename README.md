# Large Models for Unmanned Autonomous Systems Testing

**A living, evidence-grounded companion to the survey _Unmanned Autonomous Systems Testing in the Era of Large Models: State of the Art, Challenges, and Opportunities_.**

[![Validate](https://github.com/WANGLEVY9/Survey/actions/workflows/validate.yml/badge.svg)](https://github.com/WANGLEVY9/Survey/actions/workflows/validate.yml)
[![Explorer](https://img.shields.io/badge/interactive-explorer-0F766E)](https://wanglevy9.github.io/Survey/)
[![License](https://img.shields.io/github/license/WANGLEVY9/Survey)](LICENSE)
[![Contributions](https://img.shields.io/badge/contributions-welcome-B45309)](CONTRIBUTING.md)

<p align="center">
  <img src="assets/figures/survey-overview.svg" alt="Overview of three autonomous-system domains, the four-stage testing loop, five model-technique families, and four reliability priorities." width="100%">
</p>

The repository tracks how large language, vision-language, and multimodal models support testing for **autonomous driving systems, uncrewed aerial vehicles, and robotic systems**. It is designed as a maintained research instrument rather than a static reading list: every summary figure and export is regenerated from the same structured catalog.

## Start here

| I want to… | Go to |
|:---|:---|
| Search and filter all studies | **[Interactive explorer](https://wanglevy9.github.io/Survey/)** |
| Read the complete table | **[Paper catalog](CATALOG.md)** |
| Cite the collection | **[BibTeX](data/papers.bib)** |
| Analyze the data | **[Papers CSV](data/papers.csv) · [Assignments CSV](data/assignments.csv) · [JSON](data/papers.json)** |
| Understand definitions and counts | **[Data provenance](DATA.md)** |
| Suggest a new study | **[New-paper issue](https://github.com/WANGLEVY9/Survey/issues/new?template=new-paper.yml)** |
| See what changed | **[Update log](NEWS.md)** |

## The collection at a glance

<!-- BEGIN GENERATED SUMMARY -->
| Measure | Value |
|:---|---:|
| Curated studies | **135** |
| Classification assignments | **444** |
| Autonomous driving / UAV / robotics / cross-domain | **90 / 14 / 29 / 2** |
| Publication span | **2022–2026** |
| Records with DOI / arXiv identifier | **104 / 104** |
| Snapshot | **2026-12-11** |
<!-- END GENERATED SUMMARY -->

The catalog counts unique papers in the survey’s ten RQ classification tables. It preserves multi-label classifications and distinguishes them from unique-study totals. The manuscript’s current §3.2 reports 131 studies; the table-level source contains 135. This known editorial difference is documented rather than silently normalized. See [Data provenance](DATA.md).

## Three questions, one research map

### RQ1 — Where do large models enter the testing process?

- **Test scenario generation:** scenario descriptions and programs, scenario evaluation and optimization, and test oracles.
- **Test execution:** configuration and orchestration, followed by evaluation of logs, trajectories, and rollout videos.
- **Fault localization and diagnosis:** locating implicated components or steps and explaining fault types and causes.
- **Test repair:** online intervention during execution and offline revision of code, plans, rules, or training artifacts.

### RQ2 — How are models adapted and supported?

The technique taxonomy covers **prompt engineering, fine-tuning, retrieval-augmented generation, multi-agent collaboration, and other techniques** such as distillation, tool augmentation, and formal-methods integration. Hallucination prevention and mitigation are tracked as cross-cutting reliability mechanisms.

### RQ3 — What makes the resulting evidence trustworthy?

The analysis connects five model capabilities—memorization, reasoning, generalization, diversification, and tool/environment interaction—to **system-, module-, and function-level testing**. It also examines validity, evidence-grounded assessment, requirement traceability, simulation fidelity, and reproducible comparison.

<p align="center">
  <img src="assets/figures/taxonomy.svg" alt="Detailed three-question taxonomy of testing activities, model techniques, capabilities, levels, and reliability." width="100%">
</p>

## Figures and findings

All numerical figures below are generated from the catalog. SVG and PDF are available for publication use; PNG is rendered at 300 dpi.

### Publication timeline

<p align="center">
  <img src="assets/figures/publication-timeline.svg" alt="Annual study counts by domain from 2022 to 2026 with cumulative catalog growth." width="100%">
</p>

### Research landscape

<p align="center">
  <img src="assets/figures/research-landscape.svg" alt="Distinct study and assignment counts for each testing activity and model technique." width="100%">
</p>

<details>
<summary><strong>Domain-by-RQ matrices</strong></summary>
<br>
<p align="center">
  <img src="assets/figures/domain-rq-matrices.svg" alt="Heatmaps of distinct study counts across system domains, testing activities, and model techniques." width="100%">
</p>
</details>

### Research agenda

<p align="center">
  <img src="assets/figures/research-agenda.svg" alt="Four testing challenges paired with research directions and concrete measurements." width="100%">
</p>

Figure sources and regeneration instructions live in [`scripts/make_figures.py`](scripts/make_figures.py). Conceptual diagrams are hand-authored, accessible SVG with descriptive titles and text alternatives.

## Continuous updates without unreviewed inclusion

The update pipeline deliberately separates **discovery** from **curation**:

1. A scheduled workflow queries scholarly metadata for recent candidate works.
2. Candidates are deduplicated against the catalog and written to `data/candidates.json`.
3. Automated checks can update a pull request; they do **not** accept a paper into the evidence base.
4. A maintainer reviews full text, scope, domain, RQ labels, and provenance before moving a record into `data/papers.json` and `data/assignments.json`.
5. CI validates identifiers and counts, rebuilds every export and figure, rejects stale text exports, and checks figure content and file integrity.

This prevents a keyword match from being misrepresented as a reviewed inclusion decision.

## Reproduce the repository

Python 3.11+ is recommended. The browser explorer itself has no framework or build-step dependency.

```bash
python -m pip install -r requirements.txt
python scripts/build.py
python scripts/make_figures.py
python -m unittest discover -s tests -v
python -m http.server 8000 --directory docs
```

Then open `http://localhost:8000`. See [Contributing](CONTRIBUTING.md) for the paper schema and review checklist.

## Repository layout

```text
assets/figures/       Conceptual SVG and reproducible SVG/PNG/PDF graphics
data/                 Canonical JSON, review queue, CSV, BibTeX, and summary
docs/                 Framework-free GitHub Pages explorer and browser data
scripts/              Import, build, visualization, discovery, and validation tools
tests/                Data-contract and regression tests
.github/              Issue forms, PR checklist, CI, and scheduled discovery
CATALOG.md            Generated human-readable paper catalog
DATA.md               Definitions, provenance, and reconciliation notes
NEWS.md               Curated update history
```

## Citation and manuscript status

The survey manuscript is currently in preparation. Its canonical public citation and DOI will be added when available. The collection can already be reused through the versioned JSON, CSV, and BibTeX exports; cite individual studies from their linked publisher or repository records.

## License

Released under the [MIT License](LICENSE). Third-party papers, titles, identifiers, and linked materials remain subject to their respective terms.
