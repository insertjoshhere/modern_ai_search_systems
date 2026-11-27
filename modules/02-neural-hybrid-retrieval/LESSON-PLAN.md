# Day 2 Lesson Plan — Neural & Hybrid Retrieval

> Skeleton only: headings and section stubs. Fill each `[...]` with content
> later. Timetable and block durations: [daily timetable](../../resources/daily-timetable.md).

## At a glance

- **Era:** 2 — Neural & Hybrid Retrieval
- **Goal in one line:** [move the intelligence into the embedding; retrieve by meaning, then fuse with lexical]
- **Labs:** [2.1 Hybrid retrieval (dense + BM25 + RRF)] · [2.2 EBR serving — Airbnb]
- **Prerequisites:** [Day 1; BM25 understood]
- **Module README:** [./README.md](./README.md)

## Learning objectives

By end of day the learner can:

1. [Explain embeddings and vector similarity]
2. [Contrast bi-encoders and cross-encoders and say when to use each]
3. [Build a hybrid retriever and fuse rankings with RRF]
4. [Explain chunking and retrieval evaluation]
5. [Reason about ANN serving trade-offs using the Airbnb case]
6. [State the wall — single lookup isn't enough — that motivates Day 3]

## Concept coverage map

Every Era 2 concept, how it's taught, and where. Timings are a guide; coverage
is not cut to fit them (see [coverage > clock](../../resources/daily-timetable.md#coverage-comes-before-the-clock)).

| Concept | How | Block |
|---------|-----|-------|
| Embeddings; cosine / dot-product similarity | [lecture] | Concept 1 |
| Bi-encoders (fast, first-stage) | [lab] | Concept 1 → Lab 1 |
| Cross-encoders (accurate, re-rank) | [demo] | Concept 1 |
| ANN search; HNSW; speed/recall trade-off | [lab] | Concept 1 → Lab 1 / Lab 2 |
| Hybrid retrieval + Reciprocal Rank Fusion | [lab] | Concept 1 → Lab 1 |
| Chunking strategies | [demo] | Concept 1 |
| Evaluation: recall@k; re-ranking quality | [demo] | Concept 1 |
| Airbnb EBR: two-tower; offline/online split | [lecture] | Concept 2 |
| Contrastive training; hard negatives | [lecture] | Concept 2 |
| ANN under constraints: IVF vs. HNSW, updates, filters | [lab] | Concept 2 → Lab 2 |
| Similarity → cluster balance (dot vs. Euclidean) | [lab] | Concept 2 → Lab 2 |

## Lessons

Each concept is a separate file in [`./lessons/`](./lessons) with a one-paragraph summary:

1. [Embeddings & similarity](./lessons/01-embeddings-similarity.md) · [lecture]
2. [Bi-encoders](./lessons/02-bi-encoders.md) · [lab]
3. [Cross-encoders](./lessons/03-cross-encoders.md) · [demo]
4. [ANN search & HNSW](./lessons/04-ann-hnsw.md) · [lab]
5. [Hybrid retrieval & RRF](./lessons/05-hybrid-rrf.md) · [lab]
6. [Chunking strategies](./lessons/06-chunking.md) · [demo]
7. [Retrieval evaluation](./lessons/07-retrieval-evaluation.md) · [demo]
8. [Case study: Airbnb EBR](./lessons/08-airbnb-case.md) · [lecture]
9. [Two-tower architecture](./lessons/09-two-tower.md) · [lecture]
10. [Contrastive training & hard negatives](./lessons/10-contrastive-training.md) · [lecture]
11. [ANN under real constraints & cluster balance](./lessons/11-ann-constraints-cluster-balance.md) · [lab]

## Opening & orientation (9:00–9:20)

- [Recap Day 1's wall: vocabulary mismatch]
- [Today: meaning as geometry]
- [Goal and the two labs]

## Concept block 1 (9:20–10:30) — Dense retrieval & hybrid search

> Dense-heavy day; this block may overrun. Cross-encoder and chunking demos are
> the natural overflow into the afternoon if time is tight before Lab 1.

### Embeddings & similarity [lecture]
- [Text → vector; cosine vs. dot-product similarity]

### Bi-encoders [lab]
- [Encode query and doc separately; fast first-stage retrieval; lead-in to Lab 1]

### Cross-encoders [demo]
- [Joint encoding; accurate but expensive; used for re-ranking]
- [Demo: re-rank a small candidate set and show the ordering change]

### ANN search & HNSW [lab]
- [Why exact search doesn't scale; HNSW graph; speed/recall trade-off]
- [Feeds both labs]

### Hybrid retrieval + RRF [lab]
- [Why pure dense misses rare identifiers; lexical fallback]
- [Reciprocal Rank Fusion; lead-in to Lab 1]

### Chunking [demo]
- [How chunk size/overlap changes what gets retrieved]
- [Demo: same query over two chunkings]

### Retrieval evaluation [demo]
- [recall@k; measuring re-ranking quality]
- [Demo: compute recall@k for a dense vs. hybrid run]

## Break (10:30–10:45)

## Lab 1 (10:45–12:15) — Hybrid retrieval (dense + BM25 + RRF)

- **Lab:** [link to labs/<lab-2.1>]
- [Embed a corpus; build an HNSW index; dense query]
- [Fuse with BM25 via RRF]
- **Checkpoint:** [fused ranking beats either alone]
- **Instructor notes:** [embedding model choice / offline fallback]

## Lunch (12:15–13:15)

## Concept block 2 (13:15–14:15) — From theory to production serving

### Case study framing [lecture]
- [Airbnb Embedding-Based Retrieval; what problem it solved]

### Two-tower architecture [lecture]
- [Listing tower vs. query tower; offline/online split and why]

### Contrastive training [lecture]
- [Positive/negative pairs; why hard negatives beat random ones]

### ANN choice under real constraints [lab]
- [Updates, filters, memory; why IVF over HNSW here; lead-in to Lab 2]

### Similarity → cluster balance [lab]
- [Dot product vs. Euclidean; magnitude and count-based features]
- [Lead-in to Lab 2's Finding 1]

## Break (14:15–14:30)

## Lab 2 (14:30–16:00) — EBR serving: IVF vs. HNSW (Airbnb)

- **Lab:** [labs/lab-2.2-ebr-serving](./labs/lab-2.2-ebr-serving/README.md)
- [Implement cluster assignment under both metrics]
- [Implement IVF search (cluster = filter) and the graph index's bounded post-filter]
- [Run run_lab.py; interpret the four findings]
- **Checkpoint:** [4 PASS lines — Euclidean balances better; IVF wins under updates + filters]
- **Instructor notes:** [this lab is already built + verified; have learners predict before running]

## Wrap-up & bridge to tomorrow (16:00–16:45)

- [Debrief: recall isn't the only axis]
- [Discussion prompts: when would HNSW still be the right call?]
- **The wall:** [a single semantic lookup can't do multi-hop or pick the right source — set up Day 3 routing]

## Materials & setup

- [Embedding model or cached embeddings]
- [Lab 2.2 runs offline on numpy — no extra setup]

## Instructor notes

- [Timing risks: Lab 2.1 embedding setup can eat time; pre-cache embeddings]
- [Common sticking points: RRF constant k; metric confusion]
- [Stretch options: cross-encoder re-rank; sweep nprobe/ef in Lab 2.2]
