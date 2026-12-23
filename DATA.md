# Data provenance and definitions

## Authority and snapshot

The initial catalog was migrated from the curated workbook `TOSEM2026_论文清单双视图.xlsx`, corresponding to manuscript snapshot **2026-12-11** and Overleaf Git commit **`7d6159d4ee`**. The survey manuscript is `sample-acmsmall.tex` in Overleaf project `tosem2026`.

The repository does not treat a scholarly-database hit as proof of eligibility. Discovery, metadata verification, and inclusion are separate states.

## Counts and the known reconciliation difference

| Population | Count | Use |
|:---|---:|:---|
| Unique papers in the ten RQ classification tables | **135** | Canonical public catalog and all generated charts |
| Paper–category assignments in those tables | **444** | Multi-label analysis and detailed filters |
| Manuscript §3.2 reported included studies | **131** | Manuscript narrative awaiting editorial reconciliation |
| Application references in the inventory’s domain sheets | **143** | 135 table papers plus 8 prose-only application references; not silently mixed into the core catalog |

The domain totals for the canonical 135-study catalog are **90 ADS, 14 UAV, 29 robotics, and 2 cross-domain**. Year totals are **1 (2022), 7 (2023), 36 (2024), 59 (2025), and 32 (2026)**. The 2026 count is a snapshot, not a complete publication year.

The workbook itself flags the 131-versus-135 difference. This repository exposes it so future editors can reconcile the manuscript against named records instead of forcing the data to match a prose total.

## Entities

### `data/papers.json`

One record per unique study. Required public fields:

- `id`: stable inventory identifier (`P###`), never recycled for a different work;
- `title`, `year`, `domain`, `domains`, `authors`, `url`;
- `doi`, `arxiv`, `pdf_url`: empty string when not available, never invented;
- `venue`: source-recorded venue; an empty value means “not recorded,” not “arXiv”;
- `rqs`: research questions evidenced by at least one curated assignment;
- `citation_key`, `citation_number`, `source_lines`, `access_status`, `note`: manuscript traceability.
- `publication_date`, `citation_count`, `influential_citation_count`, `citation_source`, `citation_checked_at`: public metadata snapshot, currently Semantic Scholar.
- `abstract`, `abstract_source`: public abstract when available.
- `models`, `models_reviewed`: model names mentioned in title/abstract, with evidence snippets; not a verified list of used models unless `models_reviewed` is true.
- `model_families`, `inferred_model_families`: LLM/VLM/MLLM/Diffusion/World families from reference mapping or conservative title/abstract inference.
- `code_url`, `project_url`, `hardware`: recorded or reference-verified links and hardware; empty means unrecorded, not absent.
- `s2_paper_id`, `s2_title`, `s2_match_status`, `s2_venue`, `reference_match`: enrichment provenance.

### `data/assignments.json`

One record per curated classification relationship:

- `paper_id`, `rq`, `table`, `table_title`;
- `category` and ordered `category_path`;
- `domain`: the domain for this specific assignment, which can differ from the paper’s primary domain;
- `description`, `citation_key`, and manuscript `source_line`.

A paper can occur in several families and subcategories. Therefore:

- **Study counts** deduplicate `paper_id` within the stated group.
- **Assignment counts** count classification relationships and are always labeled separately.
- Domain × RQ cells need not sum to 135 because multi-domain and multi-RQ papers are intentional.
- `Hallucination Handling` is represented under RQ3 as a cross-cutting reliability label, not as a model-adaptation technique.

### `data/candidates.json`

Newly discovered, not-yet-reviewed works. Each candidate must include a DOI or arXiv identifier, a title, a discovery query, and `review_status: pending`. Scheduled automation may add or refresh candidates but may not set `review_status: accepted`.

## Scope shorthand

- **ADS:** autonomous driving systems.
- **UAV:** uncrewed aerial vehicles and systems.
- **Robotics:** robotic manipulation, navigation, planning, control, and embodied systems.
- **Cross-domain:** a record with curated assignments in more than one domain.

The repository uses “uncrewed” in newly written prose while preserving source titles verbatim.

## Links and access labels

`access_status` is inherited from the source inventory. “已验证 PDF” records that the source audit observed a PDF signature; it does not claim that the linked full text will remain openly accessible forever. Publisher access controls and later title changes are preserved in `note` where known.

## Metadata enrichment

`scripts/enrich_metadata.py` refreshes public metadata without changing curated titles, years, domains, or RQ assignments. It matches records by DOI/arXiv through the Semantic Scholar batch API. Citation counts are snapshots and will change over time. Model extraction is intentionally conservative and labeled as mention/family evidence; it must not be read as a confirmed experimental configuration.

The FM-AD-Survey README is used only as a secondary source for overlapping records, primarily to map already-published code/project links, hardware, and model-family context. Those mappings are marked with `reference_match`.

## Resources

`data/resources.json` is generated by `scripts/build_resources.py`. Simulator/dataset usage counts are case-sensitive proper-noun matches over paper titles and abstracts, so they are lower bounds (full texts are not parsed). Entries with zero usage are retained as community resources and are not claimed to be used by the corpus. Model-family counts come from `model_families`.

## Derived files

The following are generated and must not be edited manually:

- `CATALOG.md`;
- `data/papers.csv`, `data/assignments.csv`, `data/papers.bib`, `data/summary.json`, `data/enrichment_report.json`, `data/resources.json`;
- `docs/data/catalog.json`;
- numerical figures under `assets/figures/` (the three conceptual SVG diagrams are hand-authored).

Run `python scripts/build.py && python scripts/make_figures.py` after changing canonical data.
