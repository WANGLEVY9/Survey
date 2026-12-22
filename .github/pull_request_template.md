## What changed

<!-- Summarize the record, correction, or infrastructure change and why it is needed. -->

## Evidence

<!-- Link authoritative sources for new metadata or classifications. For generated-only changes, state the source data. -->

## Scope and counting

- [ ] Automated discovery results remain candidates and are not represented as reviewed inclusions.
- [ ] New or changed RQ/domain labels are supported by the paper's methods or experiments.
- [ ] Stable IDs and unknown identifiers are preserved; no DOI/arXiv ID is guessed.
- [ ] Study counts and multi-label assignment counts remain distinct.

## Verification

- [ ] `python scripts/validate_data.py`
- [ ] `python scripts/build.py && python scripts/make_figures.py`
- [ ] `python -m unittest discover -s tests -v`
- [ ] Generated files are included and introduce no unintended differences.
- [ ] Browser-facing changes were checked at desktop and mobile widths with keyboard navigation.
