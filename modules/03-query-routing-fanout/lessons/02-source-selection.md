# Lesson 3.2 — Source Selection

**Tag:** [lab] · **Block:** Concept 1 → Lab 1 · **Day:** 3 — Learned Query Routing & Fan-Out

## Summary

Different questions are answered best by different backends: structured facts by
SQL, semantic matches by a vector store, fresh or niche information by a web or
tool API. This lesson covers how a router reads features of a (sub-)query to
choose the right source, and why sending everything to one backend leaves
answers on the table. It is the decision each sub-query in Lab 1 has to make
correctly.

## Different questions, different backends

No single backend answers everything well. Each is strong on a different shape of
question, and routing to the wrong one quietly loses answers:

| Backend | Best at | Weak at |
|---------|---------|---------|
| **SQL / structured DB** | Precise facts, aggregates, filters ("revenue in Q3 2026") | Fuzzy or semantic phrasing |
| **Vector store** | Semantic matches, "find me something like this" | Exact IDs, fresh data, exact counts |
| **Web / search API** | Fresh, broad, long-tail facts ("who won last night") | Latency, cost, reliability |
| **Tool / function** (calculator, code, unit convert) | Exact computation and deterministic ops | Anything not expressible as a call |

Send "what is 17% of 4,320?" to a vector store and it retrieves documents *about*
percentages instead of computing the answer. Send "find hotels with a vibe like a
Tuscan villa" to SQL and there is no column for "vibe." The strengths barely
overlap, which is exactly why one backend is never enough once you have several.

## How a router chooses

Source selection reads **features of the (sub-)query** and maps them to a backend.
Useful signals:

- **Surface form** — pure numbers and operators suggest a calculator; a quoted
  exact string or an ID pattern suggests lexical/SQL; natural-language description
  suggests vectors.
- **Entities and intent** — a named database entity points at SQL; a "like/similar
  to" intent points at the vector store.
- **Freshness need** — words like *latest*, *today*, *current* point at the web,
  because any precomputed index is stale by definition.
- **Expected answer type** — a single fact vs. a ranked list vs. a computed number.

As in Lesson 3.1, the mapping can be heuristic (rules over these features) or
learned (a classifier trained on labeled query→backend examples). The same
feature set feeds either.

## The cost of defaulting to one source

The failure this lesson guards against is the lazy default: route everything to
the vector store because it is the newest, shiniest backend. It will *return
something* for every query — that is the trap — but for an exact count, a fresh
fact, or an arithmetic question, "something" is confidently wrong. Good source
selection is often what separates a right answer from a plausible-sounding wrong
one, which is why each sub-query in Lab 1 must pick its backend deliberately
rather than falling through to a default.

## Ties to

- Builds on: routing policy (Lesson 3.1).
- Lab: built hands-on in Lab 3.1.
