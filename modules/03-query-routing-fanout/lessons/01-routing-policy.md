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

## Real-world examples

Routing as a policy is not a classroom abstraction — it is a live production
pattern. Three instances, from most to least formally documented:

- **RouteLLM** (LMSYS / UC Berkeley Sky Computing Lab, 2024) — a learned router
  that sends each query to a strong (expensive) or weak (cheap) model, trained on
  human preference data. The released routers reportedly cut cost substantially
  while holding most of GPT-4-level quality on standard benchmarks. This is the
  cleanest cited example of the heuristic-vs-learned and quality-minus-cost
  trade-offs this day is built around, and it feeds directly into Lesson 3.7.
  ([blog](https://lmsys.org/blog/2024-07-01-routellm) ·
  [paper, arXiv:2406.18665](https://arxiv.org/abs/2406.18665) ·
  [code](https://github.com/lm-sys/routellm))
- **Cluster → route → escalate cascades** — a documented two-stage policy: send
  each query to its cheapest capable model, then escalate only low-quality
  outputs to a stronger one, retaining ~97–99% of the strongest model's accuracy
  at lower per-token cost. A real instance of the *"in what order, and how much"*
  decision, previewing the fan-out and stop-condition logic of Lessons 3.4 and
  3.8. ([arXiv:2606.27457](https://arxiv.org/pdf/2606.27457v1))
- **"Auto" model selection in coding assistants** (e.g. Kiro, Cursor) — the
  instance you are probably using right now. When the assistant is set to pick a
  model automatically, it is running a router: given the request and its context
  (task type, size, conversation state), it chooses which model to dispatch to,
  balancing capability against cost and latency. The experts here are whole
  models rather than search backends, but the gate is the same. Note this is an
  *illustrative* example, not a cited one: the exact policy is proprietary and
  not publicly documented, so treat it as a familiar shape of the pattern rather
  than a specified system.

The through-line: in every case a gate reads the request, picks a handler, and
pays for picking wrong — exactly the policy defined above.

## The thread for the day

Every later lesson is one decision of this policy made precise: *where* to send a
sub-query (3.2), *how* to split the query (3.3), *how* to run the pieces and merge
them (3.4), the *same pattern* inside models and tools (3.5–3.6), and finally
*how much* to spend, framed as reward = quality − cost (3.7–3.8). Hold onto the
one-line definition — a router is a policy mapping state to the next action — and
the rest of the day is filling in what the states, actions, and rewards are.

## Ties to

- Feeds: source selection (Lesson 3.2) and routing-as-RL (Lesson 3.7).
