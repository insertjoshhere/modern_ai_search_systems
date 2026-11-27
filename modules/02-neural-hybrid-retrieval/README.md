# Era 2 — Neural & Hybrid Retrieval

> Dense embeddings, bi-encoders vs. cross-encoders, ANN indexes (HNSW),
> Reciprocal Rank Fusion: understanding meaning even when keywords don't match.

**Teaching this?** See the [Day 2 lesson plan](./LESSON-PLAN.md) for a 9-to-5
timetable mapping these concepts onto two labs.

## Where this era sits in the arc

Era 1 could only match strings. Here the intelligence moves into the
**embedding**: text becomes a vector in a space where *meaning* is geometry, so
"car" and "automobile" land near each other. But pure dense retrieval has its
own blind spots, which is why the mature answer is **hybrid** — dense and
lexical working together.

## What it solved

- **Vocabulary mismatch** and conceptual matching: retrieve by meaning, not
  surface form.
- A model of **intent**: semantically similar queries retrieve similar results.

## Where it hit a wall

- **Single-vector bottleneck:** compressing a whole document into one vector
  loses detail; long or multi-topic documents suffer.
- **Weak multi-hop reasoning:** a single similarity lookup can't chain facts.
- **Rare exact identifiers:** product codes, error numbers, and names are often
  missed without a lexical fallback — hence hybrid retrieval.

This motivates Era 3: if a single lookup isn't enough, *decompose and route*.

## Key concepts

- Embeddings and vector similarity (cosine / dot product).
- **Bi-encoders** (encode query and doc separately, fast) vs. **cross-encoders**
  (joint encoding, accurate, used for re-ranking).
- Approximate nearest neighbor search; **HNSW** graphs and the speed/recall
  trade-off.
- **Hybrid retrieval** and **Reciprocal Rank Fusion (RRF)** to combine dense and
  BM25 rankings.
- Chunking strategies and why they matter.
- Evaluation: recall@k for retrieval, and re-ranking quality.

> **In the workplace.** **Freshness** stops being abstract here. The Airbnb case
> below (and Lab 2.2) measures the *cost of a single update* and shows it driving
> a core architecture choice — frequent price/availability changes made a graph
> index too expensive to keep fresh, so they chose IVF. Keeping embeddings
> current as the corpus changes is a first-order design constraint, not an
> afterthought. See
> [cross-cutting concerns](../../resources/cross-cutting-concerns.md).

## Case study: Embedding-Based Retrieval at Airbnb

Airbnb's engineering write-up on their first Embedding-Based Retrieval (EBR)
system is a compact, real-world tour of this entire module. It shows the
textbook concepts surviving contact with production scale and constraints.
*(Summary below; content paraphrased from the source for licensing compliance —
read the [original article](https://airbnb.tech/ai-ml/embedding-based-retrieval-for-airbnb-search/)
for the full detail and figures.)*

What maps onto the module:

- **Two-tower bi-encoder.** Separate listing and query towers each produce an
  embedding; similarity between them drives retrieval. This is exactly the
  bi-encoder design from the Key Concepts — and they exploit its defining
  property: the listing tower is computed **offline in a daily batch job**, so
  only the small query tower runs at request time. That is the latency payoff
  bi-encoders exist for.
- **Contrastive training with hard negatives.** The model learns from
  (query, positive, negative) triples where the positive is the booked listing
  and negatives are homes the user saw (or even wishlisted) but didn't book.
  Their explicit finding: random negatives made the task too easy and the model
  underperformed — a concrete lesson in why negative sampling matters.
- **ANN serving, and a non-obvious winner.** They evaluated HNSW vs. an inverted
  file index (IVF). HNSW scored slightly better on **recall** (the module's
  retrieval metric), yet they shipped IVF. Two real-world walls decided it:
  frequent price/availability updates made HNSW's memory footprint grow too
  large, and HNSW combined poorly with Airbnb's heavy use of geographic
  **filters**. IVF's precomputed clusters double as a standard search filter, so
  it fit their existing system.
- **Similarity function has downstream consequences.** Dot product and Euclidean
  distance performed similarly for the model, but Euclidean produced far more
  balanced IVF clusters — which matters because lopsided clusters wreck IVF
  retrieval quality. Their hypothesis: dot product ignores vector magnitude, and
  their count-based features make magnitude meaningful.

**Hands-on:** [Lab 2.2 — Why Airbnb shipped IVF over HNSW](./labs/lab-2.2-ebr-serving/README.md)
turns this case study into code. You implement both index types on a small
synthetic dataset and reproduce the decision for yourself.

Why it's a good teaching example:

- It reframes "ANN = HNSW" (the module's default) as a *trade-off*, not a law:
  recall is only one axis; update rate, memory, and filter interaction can flip
  the decision.
- It connects the abstract "speed/recall trade-off" to concrete operational
  forces you rarely see spelled out.
- The result was a statistically significant lift in bookings, so the
  engineering choices have a measurable payoff to discuss.

Discussion prompts:

1. The module lists HNSW as the go-to ANN index. Which specific Airbnb
   constraints overrode that, and would they apply to a mostly-static corpus?
2. Why did random negatives fail? Relate this to what the embedding space has to
   learn to be useful for retrieval.
3. How does the offline listing tower / online query tower split follow directly
   from the bi-encoder architecture?

## Labs

| Lab | Goal | Success criterion |
|-----|------|-------------------|
| 2.1 Hybrid retrieval (dense + BM25 + RRF) | Build a dense bi-encoder retriever and an HNSW index, then fuse with BM25 via Reciprocal Rank Fusion | Fused ranking beats either dense or BM25 alone on the eval set |
| [2.2 EBR serving (Airbnb)](./labs/lab-2.2-ebr-serving/README.md) | Implement IVF vs. HNSW-like indexes and reproduce the real trade-off | `run_lab.py` prints 4 PASS lines: Euclidean clusters balance better, and IVF beats the graph index under updates + selective filters |

Labs live in [`./labs/`](./labs). Lab 2.2 is the applied counterpart to the
Airbnb case study below.

## Readings

- TODO: Karpukhin et al., "Dense Passage Retrieval for Open-Domain QA."
- TODO: Malkov & Yashunin, "Efficient and robust ANN search using HNSW."
- TODO: Reciprocal Rank Fusion paper (Cormack et al.).
- Airbnb Engineering, ["Embedding-Based Retrieval for Airbnb Search"](https://airbnb.tech/ai-ml/embedding-based-retrieval-for-airbnb-search/) — production two-tower EBR; see the case study above.

## Checkpoint

You can explain why a system would run BM25 and dense retrieval together, and
describe a query where each one rescues the other.
