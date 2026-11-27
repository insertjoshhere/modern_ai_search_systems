# Week Plan — Modern AI Search & Answer-Finding Systems

A one-week, zero-to-hero bootcamp. One era per day, five days: a single
continuous story of how machines move from a query to a trusted answer, and how
each generation hit a wall the next was built to climb.

## Format

Five days, one era per day. Each day is a short concept read (the module README)
followed by **two hands-on labs**. Plan on roughly a full focused day per era;
the labs are where most of the time goes.

Every day follows the same [daily timetable](./resources/daily-timetable.md)
(default 9:00–16:45, with breaks and lunch). Each day has a detailed
`LESSON-PLAN.md` in its module folder that maps the era onto that timetable.

It works self-paced or instructor-led. If you only have an afternoon per era,
stretch it to two weeks of part-time evenings — the day boundaries stay the
same.

## Prerequisites

- Comfortable reading and writing Python.
- Basic linear algebra (vectors, dot products) and probability.
- No prior Information Retrieval or deep-learning experience required.

Do the [environment setup](./resources/setup.md) before Day 1.

## Daily schedule

| Day | Module | Theme | What you build | Plan |
|-----|--------|-------|----------------|------|
| **1** | [Era 1](./modules/01-lexical-link-graph/README.md) | Lexical & link-graph search | Inverted index + BM25 ranker; PageRank from scratch | [plan](./modules/01-lexical-link-graph/LESSON-PLAN.md) |
| **2** | [Era 2](./modules/02-neural-hybrid-retrieval/README.md) | Neural & hybrid retrieval | Hybrid dense + BM25 retriever with RRF; Airbnb EBR serving lab (IVF vs. HNSW) | [plan](./modules/02-neural-hybrid-retrieval/LESSON-PLAN.md) |
| **3** | [Era 3](./modules/03-query-routing-fanout/README.md) | Learned query routing & fan-out | Decompose-and-fan-out router; cost-aware routing under a budget | [plan](./modules/03-query-routing-fanout/LESSON-PLAN.md) |
| **4** | [Era 4](./modules/04-generative-synthesis/README.md) | Generative synthesis & grounded answers | Cited RAG answer engine; faithfulness check | [plan](./modules/04-generative-synthesis/LESSON-PLAN.md) |
| **5** | [Era 5](./modules/05-reasoning-space-search/README.md) | Search in reasoning space | Tree-of-Thoughts search; verifier + bounded backtracking | [plan](./modules/05-reasoning-space-search/LESSON-PLAN.md) |

## Suggested daily rhythm

- **Warm-up (~30 min):** read the day's module README. Note the wall the
  previous era hit and how today answers it.
- **Lab 1 (~2 hrs):** the foundational technique for the era.
- **Lab 2 (~2 hrs):** the applied or "meets production" variant.
- **Wrap-up (~15 min):** answer the day's "what wall remains?" prompt in a
  sentence or two. That sentence is the hook into the next day.

## Going further (optional)

After Day 5, pick a capstone:

- Extend one era's system (e.g. add a cross-encoder re-ranker to Day 2).
- Connect two eras end-to-end (e.g. Day 3 routing feeding Day 4 synthesis).

## A note on the narrative

The point of the week is the *connections*, not five isolated topics. Each day
is explicit about the wall the previous era hit and how the current one answers
it. If you can retell the five-era arc from memory at the end of the week,
you've got it.
