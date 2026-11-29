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

## The rule in code

The marginal-value rule is a short loop: probe backends cheapest-and-highest-gain
first, add a call only while it clears the bar, stop when the target is met or the
budget is spent.

```python
def budgeted_route(query, backends, target, budget, lam):
    answer, spent = None, 0.0
    # cheapest / highest expected gain first
    for b in sorted(backends, key=lambda b: b.cost / max(b.expected_gain(query), 1e-9)):
        if spent + b.cost > budget:          # hard cap: cannot afford it
            break
        if b.expected_gain(query) <= lam * b.cost:   # soft rule: gain must beat cost
            break                            # remaining calls only score worse
        answer = b.call(query, answer)
        spent += b.cost
        if quality(answer) >= target:        # good enough — bank the rest
            break
    return answer, spent
```

This is **illustrative, not production** — `expected_gain` and `quality` are the
hard parts (3.2 and 3.7 are largely about estimating them), and a real system
predicts them with a model rather than assuming them known.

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

## This is real: budgets in production

Per-query latency and cost budgets are standard practice in production search, not
a classroom device. Large-scale ranking systems commonly target a fixed
end-to-end latency (on the order of ~100 ms for interactive search) and split it
across retrieval and ranking stages — if a stage blows its slice, the whole budget
collapses. There is published work on exactly this: predicting per-query
parameters to keep queries under a *pre-specified performance budget*, trainable
without relevance judgments ([Tail Latency Minimization in Multi-Stage
Retrieval](https://arxiv.org/pdf/1704.03970v2)), and on cost-aware retrieval depth
in RAG, where the savings concentrate on simpler queries — motivating the
"easy queries finish cheap" rule above ([Cost-Aware Query Routing in
RAG](https://arxiv.org/pdf/2606.02581.pdf)).

**The 2026 twist: LLM calls dominate the cost term.** When the expensive action is
an LLM reranker or synthesis step (dollars per thousand queries, ~a second of tail
latency), the budget's main job becomes gating *that* call — spend the tokens only
on queries where they clear the marginal-value bar. The cheap lexical/vector path
handles the easy majority; the LLM is the line item the budget most has to defend.

## Why this is the business conversation

For an AI engineer, this lesson is not only how to *build* the router — it is how
to *justify* it. `quality − λ · cost` with a budget is the artifact that survives
a meeting with the people who approve the spend:

- **λ is a business decision, not a hyperparameter.** When an exec asks "why not
  use the best model on every query?", the budget is the answer: "the frontier
  model adds ~3% relevance for 10× the per-query cost; at our volume that is
  $X/month for a gain that does not move conversion." That is the marginal-value
  rule spoken as a justification.
- **Cost-per-query × volume is the feature's unit economics.** Whether an AI
  feature ships often comes down to this exact equation — what it costs at scale,
  and whether the quality is worth it. Being able to state it is what gets a
  feature approved or correctly killed.
- **The budget defends a quality tradeoff.** "Why did we cap fan-out or skip the
  reranker on this surface?" gets a quantified answer instead of a shrug — the
  difference between a defensible engineering decision and an arbitrary one.

The takeaway for the role: *"best quality on every query" is usually the wrong
answer in production* — not from laziness but because the unit economics do not
support it, and explaining **why**, in dollars and latency a stakeholder
understands, is a core AI-engineering skill.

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
