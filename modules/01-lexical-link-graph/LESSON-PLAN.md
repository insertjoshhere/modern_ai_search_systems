# Day 1 Lesson Plan — Lexical & Link-Graph Search

> Skeleton only: headings and section stubs. Fill each `[...]` with content
> later. Timetable and block durations: [daily timetable](../../resources/daily-timetable.md).

## At a glance

- **Era:** 1 — Lexical & Link-Graph Search
- **Goal in one line:** [where search begins — tokens, counts, and links; no meaning yet]
- **Labs:** [1.1 Inverted index + BM25] · [1.2 PageRank]
- **Prerequisites:** [Python; environment setup done]
- **Module README:** [./README.md](./README.md)

## Learning objectives

By end of day the learner can:

1. [Explain the inverted index and why it scales]
2. [Score and rank documents with BM25 and justify its terms]
3. [Compute PageRank and explain it as a random-surfer stationary distribution]
4. [Name and apply the core IR evaluation metrics]
5. [State the wall — vocabulary mismatch — that motivates Day 2]

## Concept coverage map

Every Era 1 concept, how it's taught, and where. Timings are a guide; coverage
is not cut to fit them (see [coverage > clock](../../resources/daily-timetable.md#coverage-comes-before-the-clock)).

| Concept | How | Block |
|---------|-----|-------|
| Tokenization, normalization, stop words, stemming | [demo] | Concept 1 |
| Inverted index (term → postings) | [lab] | Concept 1 → Lab 1 |
| TF-IDF weighting | [lecture] | Concept 1 |
| BM25 (saturation, length normalization) | [lab] | Concept 1 → Lab 1 |
| Evaluation: precision@k, recall, MRR, nDCG | [demo] | Concept 1 |
| Link graph; hyperlinks as votes | [lecture] | Concept 2 |
| PageRank (random surfer, damping, dangling nodes) | [lab] | Concept 2 → Lab 2 |
| Power iteration & convergence | [lab] | Concept 2 → Lab 2 |

## Lessons

Each concept is a separate file in [`./lessons/`](./lessons) with a one-paragraph summary:

1. [Text preprocessing](./lessons/01-text-preprocessing.md) · [demo]
2. [The inverted index](./lessons/02-inverted-index.md) · [lab]
3. [TF-IDF weighting](./lessons/03-tf-idf.md) · [lecture]
4. [BM25](./lessons/04-bm25.md) · [lab]
5. [Evaluation metrics](./lessons/05-evaluation-metrics.md) · [demo]
6. [The link graph](./lessons/06-link-graph.md) · [lecture]
7. [PageRank](./lessons/07-pagerank.md) · [lab]
8. [Power iteration & convergence](./lessons/08-power-iteration.md) · [lab]

## Opening & orientation (9:00–9:20)

- [Welcome; week arc overview — the 5 eras in one slide]
- [Framing: the one job that never changes — query → trusted answer]
- [Today's era and its promise]

## Concept block 1 (9:20–10:30) — How lexical search works

> May run past 10:30 — that's fine. The evaluation-metrics beat is the usual
> overflow; carry it into the Lab 1 debrief if needed.

### Text preprocessing [demo]
- [Tokenization, normalization, stop words, stemming]
- [Demo: run a tokenizer over a sentence; show what each step changes]

### The inverted index [lab]
- [Term → postings; why it scales to billions of docs]
- [Lead-in to Lab 1]

### TF-IDF weighting [lecture]
- [Term frequency × inverse document frequency; the intuition]

### BM25 [lab]
- [Term-frequency saturation; document-length normalization]
- [Why it beats raw TF-IDF; lead-in to Lab 1]
- [Quick worked example on a tiny corpus]

### Evaluation metrics [demo]
- [precision@k, recall, MRR, nDCG — what each measures and when to use it]
- [Demo: score a sample ranking with each metric]

## Break (10:30–10:45)

## Lab 1 (10:45–12:15) — Inverted index + BM25

- **Lab:** [link to labs/<lab-1.1>]
- [Build the index; run Boolean queries]
- [Implement BM25 scoring; rank sample queries]
- **Checkpoint:** [ranking matches the reference]
- **Instructor notes:** [common off-by-one / normalization pitfalls]

## Lunch (12:15–13:15)

## Concept block 2 (13:15–14:15) — Authority from the link graph

### The web as a graph [lecture]
- [Hyperlinks as votes; authority vs. relevance]

### PageRank [lab]
- [Random surfer model; damping factor; dangling nodes]
- [Lead-in to Lab 2]

### Power iteration & convergence [lab]
- [How the stationary distribution is computed; when it converges]

### The wall [lecture]
- [Vocabulary mismatch; no model of intent — sets up Day 2's embeddings]

## Break (14:15–14:30)

## Lab 2 (14:30–16:00) — PageRank

- **Lab:** [link to labs/<lab-1.2>]
- [Power-iteration on a toy link graph]
- [Verify convergence against hand-computed values]
- **Checkpoint:** [scores match the toy-graph answers]
- **Instructor notes:** [handling dangling nodes; iteration count]

## Wrap-up & bridge to tomorrow (16:00–16:45)

- [Debrief: what we built today]
- [Discussion prompts: when does keyword overlap fail?]
- **The wall:** ["car" vs. "automobile" — set up Day 2's embeddings]

## Materials & setup

- [Toy corpus + toy link graph in resources/datasets]
- [Any slides / reference outputs]

## Instructor notes

- [Timing risks: BM25 lab can overrun — trim the Boolean-query warm-up if needed]
- [Common sticking points]
- [Stretch options for fast finishers]
