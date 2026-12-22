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

## Derived files

The following are generated and must not be edited manually:

- `CATALOG.md`;
- `data/papers.csv`, `data/assignments.csv`, `data/papers.bib`, `data/summary.json`;
- `docs/data/catalog.json`;
- numerical figures under `assets/figures/` (the three conceptual SVG diagrams are hand-authored).

Run `python scripts/build.py && python scripts/make_figures.py` after changing canonical data.
