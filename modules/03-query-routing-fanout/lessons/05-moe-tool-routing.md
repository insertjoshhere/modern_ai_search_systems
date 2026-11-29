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

## Where the idea came from

MoE is not new — the mechanism is older than most of deep learning. A short
timeline helps students see that today's frontier models are an old idea at new
scale:

- **1991 — Origin.** "Adaptive Mixtures of Local Experts" (Jacobs, Jordan,
  Nowlan, Hinton), *Neural Computation*, introduced experts plus a learned
  gating network that routes each input to the right specialist.
- **1994 — Statistical consolidation.** Jordan & Jacobs, "Hierarchical Mixtures
  of Experts and the EM Algorithm," turned the gate into a tree and gave a clean
  EM training procedure.
- **~1994–2016 — Quiet period.** The idea lived mostly in statistics and ML
  theory, not mainstream deep learning.
- **2017 — Sparse revival.** Shazeer et al., "Outrageously Large Neural Networks:
  The Sparsely-Gated Mixture-of-Experts Layer," added top-k routing over
  thousands of experts — huge total capacity at near-constant compute per token.
  This is the direct ancestor of MoE in modern LLMs (Switch Transformer, Mixtral,
  and so on).
- **2026 — Frontier scale.** Moonshot AI's **Kimi K3** (released July 16, 2026;
  open weights July 27, 2026) is a **2.8-trillion-parameter** MoE model with
  **896 experts, of which only 16 activate per token** (~104B active params).
  It is reported as the first open "3T-class" model, and it is exactly the 2017
  sparse-gating idea at frontier scale: colossal total capacity, but compute paid
  for only a thin slice of experts per token.

The through-line across 35 years is one question restated: *don't make one model
do everything — train specialists and learn a router to pick among them.* The
mechanism scaled from a handful of small expert nets to 896 experts with 16
firing per token; the question did not change — and it is the same routing
question this module asks of search backends.

One caution: "mixture of experts" today usually means the Shazeer-style sparse
MoE *layer* inside a transformer, a narrower and more specific thing than the
original 1991 formulation. Same lineage, different scale and mechanics.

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
