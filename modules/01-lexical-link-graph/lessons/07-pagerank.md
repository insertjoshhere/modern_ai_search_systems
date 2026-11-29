# Lesson 1.7 — PageRank

**Tag:** [lab] · **Block:** Concept 2 → Lab 2 · **Day:** 1 — Lexical & Link-Graph Search

## Summary

PageRank scores a page's authority as the probability that a "random surfer"
following links lands on it. This lesson covers the random-surfer model, the
damping factor (the chance the surfer jumps to a random page), and how dangling
nodes (pages with no outlinks) are handled. It is the first time the week treats
*structure* rather than *text* as the signal, and it leads straight into
computing the scores by iteration.

## The random-surfer intuition

Imagine someone browsing the web with no goal. They start on some page and keep
clicking links at random. Every so often they get bored, give up on links
entirely, and jump to a random page by typing a fresh URL. Let them do this
forever. **PageRank is the fraction of time this surfer spends on each page.**

That single idea captures why links act as votes. A page collects surfer-time in
two ways: many pages link to it, or a few *important* pages link to it (pages
where the surfer already spends a lot of time). Importance is therefore
recursive — a page is important if important pages point to it — and PageRank is
the self-consistent solution to that circular definition.

Two wrinkles the intuition forces us to handle, both covered below:

- **The "get bored and jump" step** is the *damping factor*. Without it, rank can
  get trapped in corners of the graph.
- **Pages with no outlinks** (the surfer reaches a dead end) are *dangling nodes*
  and need an explicit rule, or probability mass leaks out of the system.

## The formula

For a page `p`, let `In(p)` be the pages linking to it and `L(q)` the number of
outlinks on page `q`. With `N` total pages and damping factor `d` (conventionally
`0.85`):

```
PR(p) = (1 - d)/N  +  d * Σ_{q ∈ In(p)}  PR(q) / L(q)
```

Read it as two terms:

- `(1 - d)/N` — the random-jump term. With probability `1 - d` the surfer
  teleports to a page chosen uniformly, so every page gets this baseline share.
- `d * Σ PR(q)/L(q)` — the link-following term. Each page `q` pointing to `p`
  passes along its *own* rank, split evenly across its `L(q)` outlinks. A link
  from a high-rank page with few outlinks is worth far more than a link from a
  low-rank page with hundreds.

Note the scores form a probability distribution: all `PR(p)` sum to `1`.

## Matrix form

Stack the scores into a vector `r` and build a **transition matrix** `M` where
`M[i, j] = 1/L(j)` if page `j` links to page `i`, and `0` otherwise. Column `j`
then holds the out-distribution of page `j` and sums to `1` (it is
*column-stochastic*). The whole system becomes one equation:

```
r = d · M · r + (1 - d)/N · 1
```

where `1` is the all-ones vector. PageRank is the vector `r` that satisfies this
— the *stationary distribution* of the surfer's walk. Lesson 1.8 shows how to
reach it by repeatedly applying the right-hand side (power iteration); here we
work a small graph by hand to see the mechanics.

## Worked example: a four-page graph

Take four pages **A, B, C, D** with these links:

```
A → B,  A → C
B → C
C → A,  C → D
D → A
```

Out-degrees: `L(A) = 2`, `L(B) = 1`, `L(C) = 2`, `L(D) = 1`. Ordering the vector
as `[A, B, C, D]`, the column-stochastic transition matrix is:

```
        from A   from B   from C   from D
to A  [   0        0       1/2       1   ]
to B  [  1/2       0        0        0   ]
to C  [  1/2       1        0        0   ]
to D  [   0        0       1/2       0   ]
```

Each column lists where that page sends its rank. Column A splits evenly to B and
C; column C splits evenly to A and D; B sends everything to C; D sends everything
to A.

**Iterating.** Start from the uniform guess `r₀ = [0.25, 0.25, 0.25, 0.25]` and
apply `r ← d·M·r + (1−d)/4` with `d = 0.85` (so the jump term adds `0.0375` to
every entry each step):

| Step | A | B | C | D |
|------|-------|-------|-------|-------|
| r₀ | 0.2500 | 0.2500 | 0.2500 | 0.2500 |
| r₁ | 0.3562 | 0.1437 | 0.3562 | 0.1437 |
| r₂ | 0.3111 | 0.1889 | 0.3111 | 0.1889 |
| r₃ | 0.3303 | 0.1697 | 0.3303 | 0.1697 |
| r₄ | 0.3221 | 0.1779 | 0.3221 | 0.1779 |
| r₅ | 0.3256 | 0.1744 | 0.3256 | 0.1744 |
| …  | …      | …      | …      | …      |
| r∞ | 0.3246 | 0.1754 | 0.3246 | 0.1754 |

To see one cell by hand, compute B at step 1. Only A links to B, and A has two
outlinks, so `PR(B) = 0.0375 + 0.85 · (0.25 / 2) = 0.0375 + 0.10625 = 0.1437`.
The vector keeps summing to `1` at every step — rank is only ever moved around,
never created or destroyed.

**Reading the result.** A and C tie at the top (`≈0.325`), B and D tie below
(`≈0.175`). That matches the structure: A and C sit on the main cycle
(A → C → A) and each pulls an extra inlink, while B and D are each fed by a single
page. The scores converge in about a dozen iterations — small graphs settle fast,
which is exactly what Lesson 1.8 makes precise.

## Damping: why `d = 0.85`

Drop the jump term (`d = 1`) and rank can pool in a subgraph that links only to
itself, starving the rest — or oscillate without settling. The random jump
guarantees the surfer can always escape to anywhere, which makes the walk
*ergodic* and the stationary distribution unique. `d = 0.85` is the value from
the original paper: follow a link roughly five times out of six, jump once.
Higher `d` trusts the link structure more but converges more slowly; lower `d`
flattens the scores toward uniform.

## Dangling nodes: plugging the leak

A **dangling node** has no outlinks — a PDF, an image, a page not yet crawled.
Its matrix column is all zeros, so when the surfer lands there, the
rank-following term sends its probability *nowhere* and mass leaks out of the
system.

Make D dangling in the example above (delete `D → A`) and iterate without any fix:
the scores drift down to `[0.1006, 0.0803, 0.1485, 0.1006]`, summing to only
**0.43**. More than half the probability has evaporated — the scores are no longer
a distribution and comparisons between them are meaningless.

The standard fix: treat a dangling node as if it links to *every* page equally.
Equivalently, redistribute its rank each step through the same random-jump
mechanism. Apply that and the example settles to a proper distribution again:

```
A ≈ 0.234   B ≈ 0.187   C ≈ 0.345   D ≈ 0.234     (sum = 1.000)
```

C now leads outright: it is the only page the dead-end still effectively feeds,
via the redistribution.

## PageRank in modern Google

The algorithm in this lesson is the 1998 original. It is worth being clear about
what Google actually runs today, because "Google uses PageRank" is now true only
in a narrow sense.

- **PageRank is one signal among many, not the ranking.** Link authority still
  feeds Google's ranking, but it sits alongside relevance, content quality,
  freshness, and user-behavior signals rather than ordering results on its own.
  The toolbar PageRank score users once saw was retired years ago; a link-based
  authority signal still exists internally, it just no longer drives the ranking
  by itself.
- **Learned models interpret the query.** A stack of machine-learning systems
  sits on top of the classic signals: RankBrain, BERT, and MUM handle query
  understanding and meaning, so matching happens on intent rather than on raw
  terms and links alone.
- **Gemini powers the generative layer.** AI Overviews and AI Mode are driven by
  Gemini, which synthesizes an answer from retrieved and ranked pages. This is a
  distinct layer: traditional retrieval and ranking (where a PageRank-style
  authority signal lives) select and order candidate documents, and the LLM then
  decides which of them to summarize and cite.

The mental model to carry forward: classic PageRank is a graph-structure
authority signal feeding a retrieval-and-ranking stage, and a large language
model like Gemini is a separate synthesis stage layered on top of that stage's
output. Later modules in this course build out exactly these layers — neural
retrieval, routing, and generative synthesis.

### "LLMs are so powerful — why not replace PageRank with embeddings or an LLM?"

This is the right question to ask, and the answer is that they measure different
things. Collapsing them is the confusion to avoid.

- **They answer different questions.** Embeddings and LLMs measure *relevance* —
  "is this page about what the query means?" PageRank measures *authority* — "do
  other pages vouch for this one?" A page can be perfectly on-topic and also be
  spam, a content farm, or wrong; semantic similarity alone cannot tell you that.
  Authority comes from the link graph, which is information *outside* the page's
  text. No amount of reading the page more cleverly recovers a signal that lives
  in who else links to it.
- **Authority resists manipulation differently.** Text-similarity signals are
  easy to game by writing text that matches the query. A link-based signal is
  harder to fake because it depends on *other* sites' behavior. The two signals
  fail in different ways, which is exactly why you want both.
- **Scale and cost put them at different layers.** PageRank is computed once over
  the whole graph, offline, and is cheap to look up at query time. Running an LLM
  over billions of candidate documents per query is infeasible. So cheap signals
  (lexical match, link authority) narrow billions of pages to a shortlist, and
  expensive models (cross-encoders, LLMs) are spent only on that shortlist. This
  funnel — cheap-and-broad first, expensive-and-precise last — is the backbone of
  every system in this course.
- **The LLM consumes the ranking; it does not perform it.** Gemini in AI
  Overviews summarizes pages that retrieval and ranking already selected. If that
  earlier stage surfaces an authoritative, relevant set, the summary is good; if
  it surfaces junk, the LLM fluently summarizes junk. Authority ranking is what
  protects the generation stage from garbage-in.

Short version: LLMs did not make authority obsolete — they made a good retrieval
and ranking stage *more* important, because now a model speaks with confidence on
top of whatever that stage hands it.

### Does PageRank decide the order results appear in?

No. This is a common misreading, so be precise about two things.

- **PageRank is query-independent.** It is computed once over the whole link
  graph and assigns each page a single authority score that has nothing to do
  with any particular query. The same page has the same PageRank whether you
  search "jaguar the animal" or "jaguar the car." So PageRank cannot, on its own,
  tell you what position a page takes for a given search — it does not even know
  what the search is.
- **Final order is a blend, and relevance leads it.** Relevance (does this page
  match what the query means?) is the dominant driver of ordering, but the final
  position comes from combining relevance with authority, freshness, quality, and
  other signals. So "more relevant shows up first" is *mostly* true, with an
  important caveat: a highly relevant but low-authority page can be outranked by
  a slightly-less-relevant page that is far more authoritative.

The clean mental model: **relevance decides who is in the running; authority and
the other signals decide the order among those who qualify.** PageRank earns its
keep as a tie-breaker and re-ranking signal that separates pages of roughly equal
relevance — not as the thing that picks the winner by itself.

## Ties to

- Builds on: the link graph (Lesson 1.6).
- Lab: built hands-on in Lab 1.2.
- Paired with: power iteration (Lesson 1.8).
