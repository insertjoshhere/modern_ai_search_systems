# Lesson 5.7 — Bounded & Adaptive Test-Time Compute

**Tag:** [lab] · **Block:** Concept 2 → Lab 2 · **Day:** 5 — Search in Reasoning Space

## Summary

Searching over reasoning is powerful but expensive, so you have to decide how
much to think and when to stop. This lesson covers bounding the search with a
budget and spending more compute only on harder problems (adaptive test-time
compute). It is the discipline that keeps Tree-of-Thoughts from blowing up in
latency and token cost, and it's the cap learners enforce in Lab 2 while holding
accuracy.

## Thinking has a cost

Every branch expanded, every thought scored, every backtrack is a model call —
tokens, latency, money. Tree search left unbounded blows up exponentially
(Lesson 5.2), so a reasoning system cannot simply "search until it finds the
answer." It must decide, explicitly, **how much to think and when to stop.** This
is the same cost discipline from Day 3 (Lesson 3.8), now spent on *reasoning*
rather than on retrieval calls — the recurring lesson that intelligence worth
having is intelligence you can afford.

The term for this axis is **test-time compute**: the work done at inference, as
opposed to training. Spending more of it — more samples, deeper trees, more
backtracks — generally raises accuracy, but with diminishing returns, so the
question is always *how much is worth it here*.

## Bounding: a hard cap

The simplest discipline is a fixed budget: cap the number of thoughts, the tree
depth, the backtracks, or a token count — and when the cap is hit, stop and return
the best verified answer found so far. A bound guarantees the search terminates
and its cost is predictable, which is what makes it shippable. Lab 2 enforces
exactly this: a budget cap the search must respect while still recovering the
correct answer.

The risk a bound introduces: stop too early and you cut off a search that was
about to succeed. So the bound is not just "stop at N" — it is "stop at N *or* when
the verifier is satisfied *or* when the best score stops improving," whichever
comes first.

## Adaptive: spend by difficulty

A fixed budget is wasteful in both directions: it over-thinks easy problems
(burning the full budget on a question answered correctly on the first sample) and
under-thinks hard ones (hitting the cap on a problem that needed more). **Adaptive
test-time compute** fixes this by letting the *problem* set the spend:

- **Easy problem** → one pass, high confidence, stop immediately. Bank the budget.
- **Hard problem** → branch, verify, backtrack, spend deeply — because here the
  extra compute actually changes the answer.

The decision rule is the marginal-value logic from Day 3, reused: keep spending
compute while an extra increment is likely to improve the answer, stop when it is
not. Difficulty can be estimated from signals the search already produces — low
confidence, chains disagreeing (self-consistency, Lesson 5.4), a verifier that
keeps rejecting. Allocate the saved budget from the easy problems to the hard ones
and total accuracy rises at the same average cost.

## The live frontier — and the last wall

Adaptive compute is where the course's final wall sits. Bounding is solved —
caps are simple. *Allocating* well is not: predicting a problem's difficulty
before solving it, and knowing the exact moment more thinking stops paying, are
open research questions in 2026 (the optional
[frontier extra content](./extra/README.md) goes deeper). This is the honest end
of the arc: reasoning-as-search *works*, and the remaining hard problem is not
whether to search but **how to spend a thinking budget wisely** — latency and
token cost against answer quality, decided per problem, in real time.

That is a fitting close. The week began with a fixed index and ends with a system
that decides, dynamically, how hard to think — the same verb, search, now turned
inward and metered.

## Ties to

- Bounds: Tree-of-Thoughts (Lesson 5.2) and backtracking (Lesson 5.6).
- Addresses: the era's latency/cost wall.
- Lab: built hands-on in Lab 5.2.
