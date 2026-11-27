# Era 3 — Learned Query Routing & Fan-Out

> RL-trained query decomposition, multi-index routers, Mixture-of-Experts / tool
> routing, speculative fan-out: deciding *where* to look and splitting hard
> questions into parallel sub-queries.

**Teaching this?** See the [Day 3 lesson plan](./LESSON-PLAN.md) for a 9-to-5
timetable mapping these concepts onto two labs.

## Where this era sits in the arc

Era 2 made a single lookup smart. But real questions span sources — some facts
live in SQL, some in a vector store, some behind a web API — and some questions
need several lookups chained or run in parallel. The intelligence now moves into
the **router**: a policy that decides what to ask, where, and in what order.

## What it solved

- **Source selection:** dynamically choose SQL vs. vector vs. web/tool per
  (sub-)query.
- **Decomposition:** break a complex question into sub-questions that can run in
  parallel (fan-out) and be recombined.

## Where it hit a wall

- **Latency and compute waste:** naive routing fans out too eagerly and pays for
  lookups it doesn't need.
- **No recovery:** static pipelines can't react when an initial sub-query
  returns junk — they just pass the junk downstream.

This sets up Era 4, where a generative layer synthesizes and can *re-query* when
evidence is weak.

## Key concepts

- Routing as a decision policy; heuristic routers vs. learned routers.
- Query **decomposition** and sub-query planning.
- **Fan-out / scatter-gather** execution and result recombination.
- **Mixture-of-Experts** and tool routing as the same idea applied to models and
  APIs.
- Speculative execution and when it pays off.
- Framing routing as an RL problem: states, actions, reward (answer quality
  minus cost/latency).

> **In the workplace.** This is where **observability & cost attribution** gets
> real: once a request fans out to several backends, you need to see which ones
> it hit, how long each took, and what each cost — otherwise a budget is
> unenforceable. Lab 3.2 already treats cost as a measured, budgeted quantity;
> attribution is what makes that budget stick. **Permissions** matter too: route
> only to sources the user is authorized to query. See
> [cross-cutting concerns](../../resources/cross-cutting-concerns.md).

## Labs

| Lab | Goal | Success criterion |
|-----|------|-------------------|
| 3.1 Decompose & fan-out | Split a multi-part question, route sub-queries to the right backend, run them in parallel | Recombined answer covers all sub-parts with the correct backend per sub-query |
| 3.2 Cost-aware routing | Add a latency/compute budget to the router | Meets a quality target under a budget cap |

Labs live in [`./labs/`](./labs).

## Readings

- TODO: survey on query decomposition / multi-hop QA.
- TODO: Mixture-of-Experts routing (e.g. Shazeer et al.).
- TODO: tool-use / function-routing references.

## Checkpoint

You can describe a query that must be decomposed, show how fan-out helps, and
explain the cost that makes naive fan-out a bad default.
