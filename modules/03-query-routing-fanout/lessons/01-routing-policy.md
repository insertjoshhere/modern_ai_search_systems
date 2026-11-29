# Lesson 3.1 — Routing as a Decision Policy

**Tag:** [lecture] · **Block:** Concept 1 · **Day:** 3 — Learned Query Routing & Fan-Out

## Summary

Once you have more than one place to look, something has to decide where a query
should go. This lesson frames routing as a decision policy: given a query, pick
what to ask, which backend to ask, and in what order. We contrast hand-written
heuristic routers (fast to build, brittle) with learned routers (adaptive,
data-hungry), establishing the vocabulary for the rest of the day and the RL
framing that justifies the cost-aware lab.

## Why routing exists now

Through Day 2 there was one place to look: a retriever. Add a SQL database, a
vector store, a web API, and a calculator tool, and a new problem appears *before*
retrieval even starts — **which of these should answer this query, and in what
order?** That decision is routing. It moves the intelligence up a level: not
"find the best document in this index" but "pick the right index, split the
question, decide when to stop."

A router makes three decisions for a query:

- **What to ask** — use the query as-is, or rewrite/split it first (Lesson 3.3).
- **Where to ask** — which backend fits each (sub-)query (Lesson 3.2).
- **In what order, and how much** — sequentially or in parallel, and when enough
  evidence is in to stop (Lessons 3.4, 3.8).

## A router is a policy

Formally, a router is a **policy**: a function from the current state (the query,
and anything retrieved so far) to an action (which backend to call, or "stop and
answer"). That one word is deliberate — it is the same "policy" that reinforcement
learning optimizes, and Lesson 3.7 cashes in the connection. For now the point is
that routing is a *sequence of decisions*, each conditioned on what the earlier
ones turned up, not a single fixed lookup.

## Heuristic vs. learned routers

There are two ways to build the policy, and the day uses both.

**Heuristic routers** encode the decision as hand-written rules:

```
if query matches /^\d+ (plus|times) \d+$/ → calculator
elif query contains a known entity        → SQL
else                                       → vector store
```

- *Strengths:* trivial to build, fast, fully predictable, no training data. A
  good first router and a sane fallback.
- *Weaknesses:* brittle. Every new query shape needs a new rule, rules collide
  and shadow each other, and the whole thing ossifies into unmaintainable
  `if/else` as the world changes.

**Learned routers** train a model to predict the best backend (or action) from
features of the query:

- *Strengths:* adapt to patterns no one hand-coded, degrade gracefully on unseen
  queries, and improve with data.
- *Weaknesses:* need labeled examples or a reward signal, are harder to debug
  ("why did it route there?"), and can fail in surprising ways.

The honest production answer is usually a blend: heuristics for the clear cases
and a cheap guaranteed fallback, a learned policy for the ambiguous middle. Lab 1
builds a heuristic router first because you cannot tell whether a learned one is
better until a simple baseline exists to beat.

## The thread for the day

Every later lesson is one decision of this policy made precise: *where* to send a
sub-query (3.2), *how* to split the query (3.3), *how* to run the pieces and merge
them (3.4), the *same pattern* inside models and tools (3.5–3.6), and finally
*how much* to spend, framed as reward = quality − cost (3.7–3.8). Hold onto the
one-line definition — a router is a policy mapping state to the next action — and
the rest of the day is filling in what the states, actions, and rewards are.

## Ties to

- Feeds: source selection (Lesson 3.2) and routing-as-RL (Lesson 3.7).
