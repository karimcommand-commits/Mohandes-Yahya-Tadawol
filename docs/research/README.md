# YATL Research

This directory contains research-only tracks that are intentionally isolated from
the frozen production/validation path.

Current tracks:
- `crisis-lab/` — Crisis & Regime Stress Lab.
- `historical-strategy-lab/` — historical walk-forward / challenger research.
- `model-lab/` — isolated external-model research critic.
- `research-intake/` — external source provenance and candidate registry.
- `historical-strategy-search/` — controlled Train search, sealed historical OOS and audit boundaries.
- `market-education/` — educational notes distilled from user-provided trading-video transcripts; not validated strategy evidence.

Rules:
- research evidence never mutates an active forward-validation registration;
- research results may create future candidate/policy versions only;
- negative findings are retained;
- historical, synthetic, forward and Live evidence remain explicitly separated;
- educational material is classified separately from empirical evidence and cannot authorize production or Live changes.

- `KNOWLEDGE-INDEX.md` — generated structural index of Markdown knowledge files, headings and SHA-256 fingerprints.
- `AI-INDEXING-POLICY.md` — required recurring semantic review and curation policy; documents the current provider-integration prerequisite.

The structural index is refreshed by `.github/workflows/knowledge-index.yml` daily and on relevant pushes. This automation does not claim that a language model is already connected; semantic AI review remains gated on configuring a provider and credentials.
