# Roadmap

A milestone is complete only when code, tests, sourced data and reproducible documentation exist.

## Milestone 0 — Foundations (implemented in v0.1)
- [x] Python package, CI and tests.
- [x] Panel and provenance validation.
- [x] Participation and spend-intensity calculations.
- [x] Aggregate demographic validation, separate from outcome analysis.
- [x] Bounded statistical utilities and CSV templates.

## Milestone 1 — Verified historical results
- [ ] Import a small ECI historical dataset.
- [ ] Verify every total against the original official report.
- [ ] Add boundary versions, checksums and transformation scripts.

## Milestone 2 — Campaign finance
- [ ] Parse selected candidate expenditure statements.
- [ ] Keep party contribution and audit accounts separate.
- [ ] Document accounting categories and double-counting risks.
- [ ] Add disclosure coverage reports.

## Milestone 3 — Advertising archives
- [ ] Prototype a lawful archive import.
- [ ] Preserve spend/impression ranges.
- [ ] Document deduplication, language/query coverage and archive gaps.
- [ ] Add platform-comparability diagnostics.

## Milestone 4 — Demographic and geographic context
- [ ] Import official census/socioeconomic tables with true reference years.
- [ ] Build versioned geographic crosswalks where defensible.
- [ ] Quantify temporal mismatch and crosswalk uncertainty.
- [ ] Keep religion data descriptive-only.

## Milestone 5 — Statistical research
- [ ] Missingness and coverage visualisations.
- [ ] Cluster/block bootstrap.
- [ ] Spatial dependence diagnostics.
- [ ] Multilevel descriptive methods after sample-size review.
- [ ] Independent reproduction and robustness checks.

## Milestone 6 — Publication
- [ ] Define a narrow research question and estimand.
- [ ] Publish reproducible code, method and limitations.
- [ ] Obtain independent review before claiming a new method improves on baselines.
