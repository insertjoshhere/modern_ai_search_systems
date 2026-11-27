# Shared resources

Material used across multiple modules: datasets, a glossary, environment setup,
and reusable utilities.

## Contents

- [`setup.md`](./setup.md) — set up a working Python environment.
- [`daily-timetable.md`](./daily-timetable.md) — the shared 9-to-5 day structure and the lesson-plan skeleton every day follows.
- [`cross-cutting-concerns.md`](./cross-cutting-concerns.md) — production concerns (ACLs, freshness, eval/regression gating, observability/cost) that recur across every era.
- [`glossary.md`](./glossary.md) — one-line definitions of the key terms per era.
- `datasets/` — small, redistributable corpora and link graphs for the labs
  (TODO: add a toy document corpus and a toy web-link graph).
- `utils/` — shared helper code the labs import (TODO: tokenizer, evaluation
  metrics such as precision@k / nDCG).

## Conventions

- Keep datasets small and license-clean so the repo stays lightweight and
  redistributable.
- Evaluation metrics live here, not duplicated per lab, so every era measures
  results the same way.
