# Lesson 3.5 — Mixture-of-Experts & Tool Routing

**Tag:** [demo] · **Block:** Concept 1 · **Day:** 3 — Learned Query Routing & Fan-Out

## Summary

Routing isn't unique to search backends — it's the same idea that powers
Mixture-of-Experts (MoE) models, which route each input to a subset of
specialized sub-networks, and LLM tool/function calling, which routes a request
to the right API. This lesson draws the parallel explicitly and demos a tiny
gating function sending inputs to different "experts," so learners see that
"decide where this goes" is one recurring pattern at several scales.

## The same idea at three scales

The routing you just built for search backends is not a search-specific trick. It
is one recurring pattern — *a gate that sends each input to a specialized
handler* — that shows up at very different scales:

| Scale | Input | "Experts" | Gate decides |
|-------|-------|-----------|--------------|
| **Search routing** (this module) | A query | SQL / vector / web / tool | Which backend answers |
| **Tool / function calling** | A user request | Available API functions | Which tool to invoke, with what args |
| **Mixture-of-Experts** (inside an LLM) | A token's hidden vector | Sub-networks of the model | Which few experts process it |

Seeing them as one pattern is the lesson. Learn to reason about a gate once — what
features it reads, how it picks, what it costs to pick wrong — and the reasoning
transfers from a search backend down to a layer inside the model generating the
answer.

## Mixture-of-Experts, briefly

An MoE layer replaces one big feed-forward network with many smaller **expert**
networks plus a small **gating network**. For each token, the gate scores the
experts and routes the token to only the top few (say 2 of 64). So only a
fraction of the model's parameters run per token: the network can be enormous in
total capacity while staying cheap per token, because most experts sit idle on
any given input. That is the same "don't call every backend, call the right one"
economics from search routing, applied to compute inside the model.

## A tiny gating function

The demo strips the gate to its essence. Score each expert for an input, pick the
best:

```
scores = gate(x)              # one score per expert
choice = argmax(scores)       # top-1 routing (top-k for more)
y      = experts[choice](x)   # only the chosen expert runs
```

Run a few inputs through and watch different inputs light up different experts —
inputs that look alike route together, and each expert specializes in the slice
it keeps receiving. That specialization is emergent: no one assigns experts to
topics; the gate and experts co-adapt during training so experts *become*
specialists in whatever they are routed.

## Why the parallel is worth drawing

Two payoffs. First, intuitions transfer: load balancing (don't let one expert or
backend get all the traffic), the cost of a wrong route, and top-k vs. top-1 are
the same concerns whether the "expert" is a SQL database or a slice of a neural
net. Second, it reframes a modern LLM as *already* a routing system inside —
which makes the whole module less a search technique and more a general principle
of how large systems stay efficient: don't do all the work, route to the part
that matters.

## Ties to

- Generalizes: source selection (Lesson 3.2).
