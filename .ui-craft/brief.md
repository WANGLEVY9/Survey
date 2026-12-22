# Design brief

## Product

A public research explorer for a living survey of large-model-based testing in autonomous driving, UAV, and robotic systems. The primary user is a researcher who needs to find a paper, compare classification coverage, verify a source, or reuse the dataset within a minute.

## Intent

Rich editorial restraint: a dense but calm analytical workbench, not a marketing landing page and not a generic admin dashboard. Real paper titles and classification paths are the visual content. The repository’s original vector diagrams provide the signature visual identity.

## Audience and voice

Researchers, reviewers, and practitioners. Use precise, sentence-case English. Never imply that discovery equals reviewed inclusion. Distinguish study counts from multi-label assignment counts at every decision point.

## Constraints

- Framework-free HTML/CSS/JavaScript; deploy directly from `docs/` with GitHub Pages.
- Canonical data only; all counts computed from `docs/data/catalog.json`.
- Deep teal is the single interface accent. Domain colors are categorical encodings, not decoration.
- Editorial serif for the page title only; system sans for controls and data.
- Search is the primary action, with ⌘K/Ctrl+K focus and `/` as an alternative.
- No modal is required for paper details: use a native `<dialog>` with focus restoration and Escape support.
- Loading, empty, and recoverable error states must preserve layout.
- Keyboard access, visible focus, reduced motion, 44px touch targets, and dark-mode contrast are release requirements.

## Signature

A command-oriented global search field combined with linked filter chips and a paper detail sheet. The first interaction should feel like a literature instrument, not a storefront.
