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

## A router in code

Stripped to its essence, the router is one function from a query (the state) to a
backend (the action) — the policy from Lesson 3.1, made runnable. The features it
reads are symbolic surface cues, so the *router* needs no embeddings even though
the vector *backend* does:

```python
import re

def route(query: str, known_entities: set[str]) -> str:
    q = query.lower()
    if re.search(r"[\d.]+\s*%|\d\s*[+\-*/]\s*\d", q):  # arithmetic
        return "calculator"
    if any(w in q for w in ("latest", "today", "current", "now")):
        return "web"            # a precomputed index is stale by definition
    if any(e.lower() in q for e in known_entities):
        return "sql"            # precise facts / aggregates
    return "vector"             # semantic fallback — the last resort, not the default
```

```python
>>> route("what is 17% of 4,320?", {"Acme Corp"})          # 'calculator'
>>> route("who won the game last night?", {"Acme Corp"})   # 'web'
>>> route("revenue for Acme Corp in 2026", {"Acme Corp"})  # 'sql'
>>> route("hotels with a Tuscan-villa vibe", {"Acme Corp"})# 'vector'
```

The `if/else` ladder is the heuristic router; a learned router keeps the same
`query -> backend` signature and only swaps the body for `clf.predict(embed(query))`.
This snippet is **illustrative, not production** — the arithmetic regex is
deliberately crude and a real router would not lean on a pattern that fragile.
The *pattern* itself, though, is production-grade: classify a request and dispatch
it to the right handler is exactly how automated customer-service systems route,
over text and voice, at scale. You meet one most days — the bank or airline line
that asks "tell me what you're calling about," then sends "where's my order" to an
order-status lookup, "I was charged twice" to billing, "reset my password" to a
self-service tool, and anything it can't place to a human agent. Same policy as
`route()` above: read the request, pick the backend, fall back when unsure.

## When a hand-written router is the right call

For a small set of operations, a heuristic source selector on the backend is not
a compromise — it is often the correct design. But the deciding factor is not the
*number* of operations alone; it is three things together:

- **Few operations** — 3–4 backends keep the rule set small and inspectable.
- **Well-separated** — their query shapes barely overlap, so few queries sit on
  the fence between two backends. Ambiguous boundaries, not branch count, are what
  make heuristics rot: rules start to collide, shadow each other, and need
  hand-tuned precedence.
- **Clean inputs** — the query arrives as reasonably well-formed text. In the
  voice / customer-service case, the hard part is often not the 4-way routing but
  the noisy transcript and wide phrasing, which can force a learned classifier
  even with only a handful of intents.

When all three hold, hand-write the router. Reach for a learned policy when the
intents multiply, the boundaries blur, or the input gets noisy — the "blend" from
Lesson 3.1: heuristics for the clear cases, a learned policy for the ambiguous
middle.

## Why good source selection is hard

Neither approach removes the hard problems; they relocate them. Heuristics fail
loudly, learned routers fail silently.

**Naive / heuristic.** Rules only cover query shapes you anticipated, so the first
unforeseen query falls through to the default (usually the vector store — the trap
below). Compound queries like "Acme's revenue *and* how it compares to rivals"
belong in two backends at once, which a single-label rule can't express (hence
decomposition in 3.3 and fan-out in 3.4). And a rule is right or wrong with no
confidence to threshold or escalate on.

**Learned / embedding-based.** The bottleneck is labels, and they are nearly
circular: knowing the "best" backend for a query often means running all of them
and grading the answers — expensive, and the answer drifts as each index changes.
Embedding proximity is not a routing signal ("what is 17% of 4,320" sits near
"explain percentages" yet routes elsewhere). Query mix and backend pool shift over
time, so a router trained on last quarter's traffic degrades quietly, and "why did
it route there?" has no inspectable answer. Worst, misroutes are unequal in cost,
so plain accuracy is the wrong training target.

Both regimes share one root difficulty — the query does not always carry an
unambiguous signal about where it belongs. That is why production blends the two,
and why Lesson 3.7 reframes routing as reward = quality − cost rather than
one-shot classification: routing quality is a downstream-answer problem, not a
label you can read off the query.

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
