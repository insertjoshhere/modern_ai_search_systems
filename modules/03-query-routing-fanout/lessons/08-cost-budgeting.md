# Lesson 3.8 — Cost & Latency Budgeting

**Tag:** [lab] · **Block:** Concept 2 → Lab 2 · **Day:** 3 — Learned Query Routing & Fan-Out

## Summary

Naive routing fans out eagerly and pays for lookups it never needed. This lesson
makes cost a first-class constraint: the router must hit a quality target while
staying under a latency/compute budget, choosing when an extra sub-query is
worth it. Learners add this budget to their router in Lab 2 and see the quality
held under the cap — the practical payoff of the RL framing.

## Making cost a first-class constraint

The RL framing (Lesson 3.7) said the objective is `quality − λ · cost`. This
lesson turns that from a scoring idea into an operational rule the router obeys
on every query: **hit a quality target while staying under a latency/compute
budget.** Without a budget, a router drifts toward eager fan-out and speculation
(Lesson 3.6) — fast and thorough, but paying for lookups it never needed. The
budget is the governor.

Two equivalent ways to state the constraint, both used in practice:

- **Hard cap:** spend at most `B` units (calls, milliseconds, dollars) per query;
  get the best answer you can within `B`.
- **Soft penalty:** keep maximizing `quality − λ · cost`, letting `λ` discourage
  spend rather than forbidding it outright.

## The marginal-value rule

The decision a cost-aware router makes over and over is: *is one more sub-query
worth it?* The answer follows directly from the reward. Adding a call is worth it
only when its **expected quality gain exceeds its cost in reward terms**:

```
add the call  ⇔  expected Δquality  >  λ · (cost of the call)
```

With `λ = 0.1` and a call that costs 1 unit, the threshold is `0.1`:

| Next call's expected Δquality | λ · cost | Worth it? |
|-------------------------------|----------|-----------|
| 0.03 | 0.10 | **No** — gain too small for the spend |
| 0.15 | 0.10 | **Yes** — gain clears the bar |

This is why eager fan-out loses: the fifth sub-query might add only 0.03 quality
(the easy wins are already in), far below its cost, so a budgeted router declines
it. The rule also explains *order* — probe the cheapest, highest-expected-gain
backends first, because once the quality target is met or the budget is spent,
the remaining calls are the ones most likely to fail the test anyway.

## Spending the budget well

A budget is not just a stopping point; it is an allocation problem across a query:

- **Easy queries should finish cheap.** A single clear lookup should stop after
  one call and bank the unspent budget — not fan out on reflex.
- **Hard queries should be allowed to spend.** A genuinely multi-part question
  earns more sub-queries, because each one clears the marginal-value bar.
- **Stop as soon as the target is met.** Once the answer is good enough, further
  calls only add cost — the marginal gain of confirming an already-good answer is
  near zero.

Spending the *same* budget on every query wastes it on the easy ones and starves
the hard ones; the budget should flow to where the marginal quality is.

## The payoff, and the day's final wall

Lab 2 adds this budget to the Lab 1 router and shows the quality target holding
*under* the cap — the concrete proof that the RL framing pays off, not just a nice
idea. A router that spends deliberately beats both naive extremes.

But notice what even a perfect router still cannot do. It finds and routes
*evidence*; it does not read that evidence, judge whether it actually answers the
question, and try again if it falls short. The pipeline is still one-directional:
decompose, fetch, recombine, done. If a backend returns junk, the junk flows
straight through to the answer — there is no loop that inspects the result and
re-queries. That inability to **recover** is Day 3's closing wall, and it is what
Day 4's self-correcting, cited generation takes up.

## Ties to

- Builds on: routing-as-RL (Lesson 3.7) and speculative fan-out (Lesson 3.6).
- Lab: built hands-on in Lab 3.2.
