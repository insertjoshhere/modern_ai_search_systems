# Lesson 1.5 — Evaluation Metrics

**Tag:** [demo] · **Block:** Concept 1 · **Day:** 1 — Lexical & Link-Graph Search

## Summary

You can't improve retrieval you can't measure. This lesson introduces the core
information-retrieval metrics — precision@k, recall, Mean Reciprocal Rank (MRR),
and normalized Discounted Cumulative Gain (nDCG) — explaining what each one
rewards and when to reach for it. We score a sample ranking with each metric so
the differences are concrete. These metrics recur every day of the week, so this
is the shared vocabulary for judging every later system.

## What we are measuring

Every metric here compares a system's *ranked list* against a set of
**relevance judgments** — which documents a human marked relevant for a query.
The question each metric answers differently: given those judgments, how good is
this ordering? Two broad concerns drive the choices:

- **Did we find the relevant documents?** (coverage — recall)
- **Are they near the top?** (ranking quality — precision@k, MRR, nDCG)

A running example throughout. For one query there are **4 relevant documents** in
the collection, and the system returns these top 10 (1 = relevant, 0 = not):

```
rank:   1  2  3  4  5  6  7  8  9  10
rel:    0  1  0  1  1  0  0  1  0  0
```

## Precision@k and Recall@k

**Precision@k** — of the top `k` results, what fraction are relevant?

```
P@k = (relevant in top k) / k
```

**Recall@k** — of all relevant documents, what fraction did we retrieve in the
top `k`?

```
R@k = (relevant in top k) / (total relevant)
```

For our ranking (4 relevant total):

| k | relevant in top k | P@k | R@k |
|---|-------------------|-----|-----|
| 1  | 0 | 0.00 | 0.00 |
| 3  | 1 | 0.33 | 0.25 |
| 5  | 3 | 0.60 | 0.75 |
| 10 | 4 | 0.40 | 1.00 |

The tension is visible: as `k` grows, recall rises (we eventually catch all 4)
but precision falls (we also drag in non-relevant results). Precision@k suits
cases where users look only at the first few results (web search); recall@k
matters when missing a relevant document is costly (legal discovery, and the
first-stage retrieval of Day 2, where a later re-ranker can only reorder what
recall already caught).

## Mean Reciprocal Rank (MRR)

MRR cares about one thing: how high is the *first* relevant result? For a query,
the reciprocal rank is `1 / (rank of first relevant)`. MRR averages that over
many queries.

In our ranking the first relevant document sits at rank 2, so `RR = 1/2 = 0.5`.
If it had been at rank 1, `RR = 1.0`; at rank 4, `RR = 0.25`. The metric drops
off sharply — rank 1 is worth four times rank 4 — which makes MRR the right
choice for known-item search and question answering, where there is essentially
one right answer and all that matters is how fast the user reaches it.

## Normalized Discounted Cumulative Gain (nDCG)

Precision@k ignores *order* within the top k and treats relevance as yes/no.
nDCG fixes both: it rewards placing relevant documents higher, and it supports
graded relevance (e.g. 0–3, not just 0/1).

**DCG** sums each result's gain, discounted by a log of its position so lower
ranks count for less:

```
DCG@k = Σ_{i=1..k}  rel_i / log₂(i + 1)
```

**nDCG** divides DCG by the *ideal* DCG (IDCG) — the score of the best possible
ordering — so the result lands in `[0, 1]` and is comparable across queries.

Compute DCG@5 on our ranking:

| pos i | rel | discount 1/log₂(i+1) | contribution |
|-------|-----|----------------------|--------------|
| 1 | 0 | 1.000 | 0.000 |
| 2 | 1 | 0.631 | 0.631 |
| 3 | 0 | 0.500 | 0.000 |
| 4 | 1 | 0.431 | 0.431 |
| 5 | 1 | 0.387 | 0.387 |

`DCG@5 = 0.631 + 0.431 + 0.387 = 1.449`. The ideal ordering puts the three
relevant docs first, giving `IDCG@5 = 1.000 + 0.631 + 0.500 = 2.562`. So:

```
nDCG@5 = 1.449 / 2.562 = 0.565
```

A score of `0.57` says the ranking is a little over halfway to ideal — it found
relevant documents but buried them below non-relevant ones. nDCG is the default
for graded, order-sensitive evaluation, which is why it recurs across every later
module.

## Choosing a metric

| Metric | Rewards | Reach for it when |
|--------|---------|-------------------|
| Precision@k | Relevant results in the top k | Users see only the first few results |
| Recall@k | Catching all relevant results | Misses are costly; first-stage retrieval |
| MRR | A relevant result ranked high | One right answer (QA, known-item) |
| nDCG | Graded relevance, high placement | Order matters and relevance has degrees |

No single number captures "good ranking." Reporting precision/recall alongside
nDCG, and watching them move together, is the honest way to judge every system
built after this.

## Ties to

- Applies to: BM25 ranking (Lesson 1.4) and every retrieval system afterward.
- Reused: Day 2 retrieval evaluation builds directly on recall@k.
