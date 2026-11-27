# Era 4 — Generative Synthesis & Grounded Answer Engines

> RAG pipelines, citation attribution, query rewriting, agentic "Deep Research"
> loops: turning retrieved evidence into a direct, cited answer instead of ten
> blue links.

**Teaching this?** See the [Day 4 lesson plan](./LESSON-PLAN.md) for a 9-to-5
timetable mapping these concepts onto two labs.

## Where this era sits in the arc

Routing (Era 3) finds evidence. Now a generative model **synthesizes** it into
an answer and attributes claims to sources. The intelligence moves into the
**synthesizer** and the loop around it — rewrite the query, retrieve, draft,
check, and sometimes retrieve again.

## What it solved

- **Direct answers:** compose multi-source evidence into a readable response.
- **Attribution:** cite which source supports which claim, so answers are
  checkable.
- **Iterative research:** agentic loops that keep going until the question is
  actually covered.

## Where it hit a wall

- **Hallucinated synthesis** when retrieval returns nothing useful but the model
  answers anyway.
- **Context-window noise:** too much retrieved text drowns the relevant part.
- **Single-pass error propagation:** one bad retrieval or draft step poisons the
  final answer with no correction.

This is the wall Era 5 climbs by treating *reasoning itself* as a search with
verification and backtracking.

## Key concepts

- The **RAG** pipeline: retrieve → augment → generate.
- **Query rewriting** and multi-query expansion.
- **Grounding and citation**: tying generated claims to retrieved spans.
- **Faithfulness vs. fluency**: an answer can read well and still be wrong.
- Agentic **Deep Research** loops: plan, retrieve, critique, iterate.
- Evaluation: faithfulness/groundedness, answer relevance, citation correctness.

> **In the workplace.** Two concerns converge here. **Permissions:** never cite
> or synthesize from a span the user isn't allowed to see — a citation can leak a
> restricted document just as surely as returning it. **Eval & regression
> gating:** the faithfulness check in Lab 4.2 is a regression test in spirit —
> teams run exactly this kind of scored eval set automatically so a quality drop
> is caught before it ships. See
> [cross-cutting concerns](../../resources/cross-cutting-concerns.md).

## Labs

| Lab | Goal | Success criterion |
|-----|------|-------------------|
| 4.1 RAG with citations | Retrieve, generate a grounded answer, and attribute each claim to a source span | Answer uses only retrieved context and every claim carries a verifiable citation |
| 4.2 Faithfulness eval | Score answers for groundedness | Catches an injected hallucination in the test set |

Labs live in [`./labs/`](./labs).

## Readings

- TODO: Lewis et al., "Retrieval-Augmented Generation."
- TODO: work on attribution / citation evaluation.
- TODO: agentic research-loop references.

## Checkpoint

You can build a RAG answer that cites its sources, and you can describe how it
fails when retrieval comes back empty.
