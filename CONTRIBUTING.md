# Contributing / authoring guide
# Contributing / authoring guide

This repository is a bootcamp skeleton. These conventions keep every day/module
consistent as content is filled in.

## Module conventions

Each module is one day of the week and lives in `modules/NN-slug/`. It contains:

- `README.md` — the concept framing (sections below).
- `LESSON-PLAN.md` — the day's timetable-mapped plan; follow the skeleton in
  [`resources/daily-timetable.md`](./resources/daily-timetable.md).
- `labs/` — exactly two labs.

The `README.md` follows the same sections, in order:

1. **Where this era sits in the arc** — connect to the previous era's wall.
2. **What it solved**
3. **Where it hit a wall** — set up the next era.
4. **Key concepts**
5. **Labs** — a table of labs with explicit success criteria.
6. **Readings**
7. **Checkpoint** — what the learner can do afterward.

The narrative links (wall → next era) are the point of the week; keep them
explicit in every module/day.

### Cross-cutting concerns

Four production concerns — permissions/ACLs, freshness/incremental indexing,
eval datasets & regression gating, and observability/cost attribution — are
documented once in
[`resources/cross-cutting-concerns.md`](./resources/cross-cutting-concerns.md).
Don't duplicate them into every lesson. Where an era naturally raises one, add a
short **"In the workplace"** callout that links to the reference. Hints, not a
sixth day.

## Labs

- **Exactly two labs per era/module.** Pick the two that best carry the era's
  core idea; fold prerequisites into a lab rather than adding a third. Number
  them `N.1` and `N.2`.
- Start each lab from [`labs/TEMPLATE.md`](./labs/TEMPLATE.md).
- Every lab needs a concrete, checkable **success criterion**.
- Put shared datasets and evaluation metrics in `resources/`, not per lab.

## Style

- Favor plain language and worked intuition over dense notation.
- Prefer small, runnable, offline-friendly examples.
- Cite primary sources in the readings section; replace `TODO` markers with
  full references as modules are written.
