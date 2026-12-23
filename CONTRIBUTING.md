# Contributing

Thank you for improving the catalog. Corrections to identifiers, titles, venues, links, and classifications are as valuable as new papers.

## Suggest a paper without editing data

Open a [new-paper issue](https://github.com/WANGLEVY9/Survey/issues/new?template=new-paper.yml) and include a DOI or arXiv identifier, a short explanation of how large models participate in testing, and the most relevant domain and RQ labels. A link alone is not enough to establish inclusion.

## Inclusion checklist

A proposed core record should satisfy the survey’s current scope:

1. The work addresses testing, verification, validation, or a directly supporting dataset, benchmark, or framework for an unmanned autonomous system.
2. A large model actively contributes to the testing pipeline; it is not merely a perception, planning, or control component of the system under test.
3. The application concerns autonomous driving, UAVs, robotics, or an explicit cross-domain setting.
4. The record has a verifiable title and a DOI, arXiv identifier, publisher page, or institutional repository page.
5. Domain and RQ assignments are supported by the paper’s methods and experiments, not only its title or keywords.

Surveys, unrelated security exploits, model-architecture-only papers, and general deployment evaluations are not automatically included. When scope is uncertain, leave the item in the candidate queue and document the decision needed.

## Add or correct a record

1. Fork and create a branch.
2. Update `data/papers.json` and the corresponding entries in `data/assignments.json`.
3. Preserve stable IDs. Never reuse an existing `P###` for another work.
4. Use empty strings for unknown identifiers; do not infer a DOI or arXiv ID from a similar title.
5. For a correction, explain the evidence in the pull request and link the authoritative source.
6. Regenerate and test:

```bash
python -m pip install -r requirements.txt
python scripts/validate_data.py
python scripts/compose_figures.py
python scripts/build_resources.py
python scripts/build.py
python scripts/make_figures.py
python -m unittest discover -s tests -v
```

7. Include all regenerated files in the pull request. CI rejects stale generated artifacts.

## Review standard for classification

For every new or changed assignment, record which part of the paper supports it. In particular:

- distinguish scenario generation from execution automation;
- distinguish execution evaluation from fault diagnosis;
- distinguish online repair from offline repair;
- distinguish static retrieval from dynamically accumulated memory;
- distinguish system-, module-, and function-level claims by the actual system under test;
- report hallucination prevention separately from post-generation detection and mitigation.

## Metadata refresh

To refresh citation counts, dates, abstracts, model mentions, and code/project links:

```bash
curl -fsSL https://raw.githubusercontent.com/TUM-AVS/FM-AD-Survey/main/README.md -o /tmp/FM-AD-Survey-README.md
python scripts/enrich_metadata.py
python scripts/build.py
python scripts/make_figures.py
```

Review `data/enrichment_report.json`. Enrichment must not alter curated classifications. If a model name or code link is wrong, correct the canonical record and explain the evidence in the pull request.

## Automated discovery

`scripts/discover.py` only refreshes candidates. It never promotes a candidate into the curated catalog. Maintainers should review the generated pull request, remove false positives, complete classification evidence, and only then edit the canonical files.

## Visual and accessibility changes

Keep numerical figures generated from canonical data. Preserve SVG text alternatives, color-independent labels, keyboard operation, visible focus, reduced-motion behavior, and readable layouts at mobile widths. Run the browser explorer locally before submitting UI changes.
