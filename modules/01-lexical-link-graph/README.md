# Era 1 — Lexical & Link-Graph Search

> Inverted indexes, BM25, PageRank: fast retrieval over billions of documents
> using exact keyword overlap and hyperlink authority.

**Teaching this?** See the [Day 1 lesson plan](./LESSON-PLAN.md) for a 9-to-5
timetable mapping these concepts onto two labs.

## Where this era sits in the arc

This is where "search" starts. There is no notion of meaning yet — only tokens,
counts, and the link structure between documents. The intelligence lives in the
**index** and in the **link graph**. It is astonishingly effective and still
underpins every modern system as the fast, exact-match backbone.

## What it solved

- Retrieve relevant documents from enormous collections in milliseconds.
- Rank by a principled score (term frequency, rarity, document length) rather
  than guesswork.
- Use the web's hyperlink structure as a crowd-sourced signal of authority.

## Where it hit a wall

- **Vocabulary mismatch:** a query for "car" never matches a document that only
  says "automobile." Exact overlap is brittle.
- **No intent understanding:** the system has no model of what the user *means*,
  only which strings they typed.

This wall is exactly what Era 2 (neural retrieval) was built to climb.

## Key concepts

- Tokenization, normalization, stop words, stemming.
- The **inverted index**: term → postings list.
- **TF-IDF** and the intuition behind term weighting.
- **BM25**: saturation and length normalization, and why it beats raw TF-IDF.
- The **link graph** and **PageRank** as the stationary distribution of a random
  surfer; damping and dangling nodes.
- Evaluation basics: precision@k, recall, MRR, nDCG.

> **In the workplace.** Two production realities land right here. **Permissions /
> ACLs:** in a real system the index must filter results by who's allowed to see
> what — enforced *during* retrieval, not bolted on after. **Freshness:** a live
> corpus changes constantly, so you update the index incrementally instead of
> rebuilding it. Both are introduced in
> [cross-cutting concerns](../../resources/cross-cutting-concerns.md).

## Labs

| Lab | Goal | Success criterion |
|-----|------|-------------------|
| 1.1 Inverted index + BM25 | Build a term→postings index, then score and rank with BM25 | Ranking matches a reference implementation on the sample queries |
| 1.2 Compute PageRank | Power-iteration on a small link graph | Scores converge and match hand-computed values on the toy graph |

Labs live in [`./labs/`](./labs). Start from the lab's skeleton and the shared
datasets in [`../../resources/`](../../resources/README.md).

## Readings

- TODO: Manning, Raghavan & Schütze, *Introduction to Information Retrieval* — chapters on indexing, scoring, and BM25.
- TODO: Page & Brin, "The Anatomy of a Large-Scale Hypertextual Web Search Engine."
- TODO: original PageRank technical report.

## Checkpoint

You can explain why BM25's term-frequency saturation matters, and you can state
in one sentence the failure that makes dense retrieval necessary.
