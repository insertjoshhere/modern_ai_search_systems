# Day 4 Lesson Plan — Generative Synthesis & Grounded Answer Engines

> Skeleton only: headings and section stubs. Fill each `[...]` with content
> later. Timetable and block durations: [daily timetable](../../resources/daily-timetable.md).

## At a glance

- **Era:** 4 — Generative Synthesis & Grounded Answer Engines
- **Goal in one line:** [turn retrieved evidence into a direct, cited answer — and measure whether it's faithful]
- **Labs:** [4.1 RAG with citations] · [4.2 Faithfulness eval]
- **Prerequisites:** [Day 3; retrieval + routing to supply evidence]
- **Module README:** [./README.md](./README.md)

## Learning objectives

By end of day the learner can:

1. [Build a retrieve → augment → generate pipeline]
2. [Attribute each claim to a source span]
3. [Explain query rewriting and agentic research loops]
4. [Distinguish faithfulness from fluency and measure groundedness]
5. [Catch a hallucination with an evaluation]
6. [State the wall — single-pass synthesis still errs — that motivates Day 5]

## Concept coverage map

Every Era 4 concept, how it's taught, and where. Timings are a guide; coverage
is not cut to fit them (see [coverage > clock](../../resources/daily-timetable.md#coverage-comes-before-the-clock)).

| Concept | How | Block |
|---------|-----|-------|
| RAG pipeline (retrieve → augment → generate) | [lab] | Concept 1 → Lab 1 |
| Query rewriting / multi-query expansion | [demo] | Concept 1 |
| Grounding & citations (claim → source span) | [lab] | Concept 1 → Lab 1 |
| Agentic "Deep Research" loops | [demo] | Concept 1 |
| Hallucinated synthesis when retrieval fails | [lecture] | Concept 2 |
| Context-window noise | [lecture] | Concept 2 |
| Single-pass error propagation | [lecture] | Concept 2 |
| Faithfulness vs. fluency | [lecture] | Concept 2 |
| Evaluation: groundedness, answer relevance, citation correctness | [lab] | Concept 2 → Lab 2 |

## Lessons

Each concept is a separate file in [`./lessons/`](./lessons) with a one-paragraph summary:

1. [The RAG pipeline](./lessons/01-rag-pipeline.md) · [lab]
2. [Query rewriting](./lessons/02-query-rewriting.md) · [demo]
3. [Grounding & citations](./lessons/03-grounding-citations.md) · [lab]
4. [Agentic "Deep Research" loops](./lessons/04-deep-research-loops.md) · [demo]
5. [Hallucinated synthesis](./lessons/05-hallucinated-synthesis.md) · [lecture]
6. [Context-window noise](./lessons/06-context-noise.md) · [lecture]
7. [Single-pass error propagation](./lessons/07-error-propagation.md) · [lecture]
8. [Faithfulness vs. fluency](./lessons/08-faithfulness-vs-fluency.md) · [lecture]
9. [Measuring faithfulness](./lessons/09-faithfulness-eval.md) · [lab]

## Opening & orientation (9:00–9:20)

- [Recap Day 3's wall: evidence without a synthesized answer]
- [Today: synthesis with attribution]
- [Goal and the two labs]

## Concept block 1 (9:20–10:30) — The RAG pipeline & grounding

### The RAG pipeline [lab]
- [Retrieve → augment → generate; lead-in to Lab 1]

### Query rewriting [demo]
- [Multi-query expansion; rewriting before retrieval]
- [Demo: show retrieval recall before/after a rewrite on a hard query]

### Grounding & citations [lab]
- [Tying each generated claim to a retrieved span; lead-in to Lab 1]

### Agentic "Deep Research" loops [demo]
- [Plan → retrieve → critique → iterate]
- [Demo: trace one loop that re-queries after a weak first retrieval]

## Break (10:30–10:45)

## Lab 1 (10:45–12:15) — RAG with citations

- **Lab:** [link to labs/<lab-4.1>]
- [Retrieve context; generate a grounded answer]
- [Attach a verifiable citation to each claim]
- **Checkpoint:** [answer uses only retrieved context; every claim cited]
- **Instructor notes:** [LLM client vs. local fallback; keep context small]

## Lunch (12:15–13:15)

## Concept block 2 (13:15–14:15) — When synthesis fails

### Hallucinated synthesis [lecture]
- [What happens when retrieval returns nothing useful but the model answers anyway]

### Context-window noise [lecture]
- [Too much retrieved text drowns the relevant part]

### Single-pass error propagation [lecture]
- [One bad step poisons the final answer with no correction]

### Faithfulness vs. fluency [lecture]
- [An answer can read well and still be wrong]

### Measuring it [lab]
- [Groundedness, answer relevance, citation correctness; lead-in to Lab 2]

## Break (14:15–14:30)

## Lab 2 (14:30–16:00) — Faithfulness eval

- **Lab:** [link to labs/<lab-4.2>]
- [Score answers for groundedness]
- [Inject a hallucination; confirm the eval catches it]
- **Checkpoint:** [eval flags the injected hallucination]
- **Instructor notes:** [deterministic test set; metric definition]

## Wrap-up & bridge to tomorrow (16:00–16:45)

- [Debrief: grounding helps but one pass still errs]
- [Discussion prompts: how would you recover from a bad retrieval?]
- **The wall:** [single-pass reasoning propagates errors — set up Day 5's search over reasoning]

## Materials & setup

- [LLM client config or local model; offline fallback]
- [Eval test set with a planted hallucination]

## Instructor notes

- [Timing risks: generation latency — pre-warm the model/client]
- [Common sticking points: citation span alignment]
- [Stretch options: add query rewriting; multi-source synthesis]
