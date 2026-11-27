# Day 5 Lesson Plan — Search in Reasoning Space (Test-Time Compute)

> Skeleton only: headings and section stubs. Fill each `[...]` with content
> later. Timetable and block durations: [daily timetable](../../resources/daily-timetable.md).

## At a glance

- **Era:** 5 — Search in Reasoning Space (Test-Time Compute)
- **Goal in one line:** [treat thinking itself as a search — branch, verify, backtrack — and close the arc back to Era 1]
- **Labs:** [5.1 Tree-of-Thoughts] · [5.2 Verifier + bounded backtrack]
- **Prerequisites:** [Day 4; a generative answer step to search over]
- **Module README:** [./README.md](./README.md)

## Learning objectives

By end of day the learner can:

1. [Frame reasoning as state-space search; connect to A* / minimax / MCTS]
2. [Distinguish chain / tree / graph of thoughts]
3. [Implement branching Tree-of-Thoughts with scoring]
4. [Add a programmatic verifier and backtracking]
5. [Bound test-time compute and reason about latency/quality/cost]
6. [Explain RLVR and when it applies]
7. [Retell the full five-era arc and how Day 5 returns to Day 1]

## Concept coverage map

Every Era 5 concept, how it's taught, and where. Timings are a guide; coverage
is not cut to fit them (see [coverage > clock](../../resources/daily-timetable.md#coverage-comes-before-the-clock)).

| Concept | How | Block |
|---------|-----|-------|
| Reasoning as state-space search (A*, minimax, MCTS) | [lecture] | Concept 1 |
| Chain / Tree / Graph of Thoughts | [lab] | Concept 1 → Lab 1 |
| Scoring intermediate hypotheses | [lab] | Concept 1 → Lab 1 |
| Self-consistency (sample & vote) | [demo] | Concept 1 |
| Verifiers: programmatic, tests, self-consistency, learned rewards | [lab] | Concept 2 → Lab 2 |
| Backtracking | [lab] | Concept 2 → Lab 2 |
| Bounded & adaptive test-time compute | [lab] | Concept 2 → Lab 2 |
| RL with Verifiable Rewards (RLVR) | [lecture] | Concept 2 |

## Lessons

Each concept is a separate file in [`./lessons/`](./lessons) with a one-paragraph summary:

1. [Reasoning as state-space search](./lessons/01-reasoning-as-search.md) · [lecture]
2. [Chain / Tree / Graph of Thoughts](./lessons/02-chain-tree-graph.md) · [lab]
3. [Scoring intermediate hypotheses](./lessons/03-scoring-hypotheses.md) · [lab]
4. [Self-consistency](./lessons/04-self-consistency.md) · [demo]
5. [Verifiers](./lessons/05-verifiers.md) · [lab]
6. [Backtracking](./lessons/06-backtracking.md) · [lab]
7. [Bounded & adaptive test-time compute](./lessons/07-bounded-adaptive-compute.md) · [lab]
8. [RL with Verifiable Rewards (RLVR)](./lessons/08-rlvr.md) · [lecture]

## Extra content — the 2026 frontier (optional)

Beyond the core day. These lessons in [`./lessons/extra/`](./lessons/extra) take
Day 5 to where reasoning/search research stands in 2025–2026. They sit **outside
the 9:00–16:45 timetable** — use them as pre-reading, an optional evening
session, or the basis of the capstone. See the
[extra-content README](./lessons/extra/README.md) for the map and caveats.

1. [The test-time scaling taxonomy](./lessons/extra/01-test-time-scaling-taxonomy.md) · [extra]
2. [Process reward models (PRMs)](./lessons/extra/02-process-reward-models.md) · [extra]
3. [Adaptive test-time compute allocation](./lessons/extra/03-adaptive-compute-allocation.md) · [extra]
4. [Deep Research agents (2026)](./lessons/extra/04-deep-research-agents.md) · [extra]

## Opening & orientation (9:00–9:20)

- [Recap Day 4's wall: single-pass synthesis errs]
- [Today: search over the model's own reasoning]
- [Goal, the two labs, and the arc coming full circle]

## Concept block 1 (9:20–10:30) — Reasoning as search

### Classic search, reborn [lecture]
- [A*, minimax, MCTS → searching over reasoning steps; the arc returns to Day 1]

### Chain / Tree / Graph of Thoughts [lab]
- [How the three structures differ; lead-in to Lab 1]

### Scoring intermediate hypotheses [lab]
- [How branches are rated before expansion]

### Self-consistency [demo]
- [Sample multiple chains and vote as a cheap baseline]
- [Demo: show accuracy of single-sample vs. vote on a few problems]

## Break (10:30–10:45)

## Lab 1 (10:45–12:15) — Tree-of-Thoughts

- **Lab:** [link to labs/<lab-5.1>]
- [Branch, score, and expand thoughts]
- [Solve a task single-pass reasoning fails]
- **Checkpoint:** [ToT solves where single-pass fails]
- **Instructor notes:** [keep branching factor small for latency]

## Lunch (12:15–13:15)

## Concept block 2 (13:15–14:15) — Verifying & bounding the search

### Verifiers [lab]
- [Programmatic checks, unit tests, self-consistency, learned reward models]
- [Lead-in to Lab 2]

### Backtracking [lab]
- [Abandoning a dead-end path and resuming from an earlier state]

### Bounded & adaptive compute [lab]
- [How much to think, when to stop; the budget in Lab 2]

### RLVR [lecture]
- [Training a policy when correctness is checkable]

### The remaining wall [lecture]
- [Latency and token cost; adaptive compute as the live frontier]

## Break (14:15–14:30)

## Lab 2 (14:30–16:00) — Verifier + bounded backtrack

- **Lab:** [link to labs/<lab-5.2>]
- [Add a programmatic verifier and backtracking]
- [Cap the search budget; hold accuracy while cutting cost]
- **Checkpoint:** [rejects wrong branches, recovers a correct answer, stays under the cap]
- **Instructor notes:** [verifier design is the crux; provide a sample verifier]

## Wrap-up & bridge: closing the arc (16:00–16:45)

- [Debrief: reasoning-as-search is Era 1's idea, reborn inside the model]
- [Retell the five-era arc end to end]
- [Capstone options: extend one era, or connect two eras end-to-end]
- [Where the field is heading / further reading — see the optional [2026 frontier extra content](./lessons/extra/README.md), esp. Deep Research agents as a capstone target]

## Materials & setup

- [LLM client or local model; sample verifier]
- [Reasoning task set with checkable answers]

## Instructor notes

- [Timing risks: ToT latency can blow the budget — bound branches/depth]
- [Common sticking points: verifier false positives]
- [Stretch options: Graph-of-Thoughts; adaptive compute policy]
