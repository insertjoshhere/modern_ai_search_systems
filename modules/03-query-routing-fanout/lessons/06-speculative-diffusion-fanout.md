# Lesson 3.6 — Speculative & Diffusion Fan-Out

**Tag:** [lecture] · **Block:** Concept 2 · **Day:** 3 — Learned Query Routing & Fan-Out

## Summary

Sometimes it pays to launch work before you're sure you need it. This lesson
covers speculative fan-out — issuing extra sub-queries early and discarding the
ones that turn out unneeded, trading compute for latency — and touches on
diffusion-style parallel fan-out as a direction the field is exploring. It sets
up the tension the afternoon resolves: aggressive fan-out is fast but wasteful,
which is exactly what a cost budget has to tame.

## Launching work before you're sure

Ordinary fan-out (Lesson 3.4) runs the sub-queries you *know* you need.
**Speculative fan-out** goes further: it launches work that *might* be needed,
before the decision to need it is made, then throws away whatever turns out
unnecessary. It is the same bet a CPU makes with speculative execution — guess
the branch, start early, discard on a misprediction — applied to routing.

The reason to do it is latency. If deciding whether a sub-query is needed is
itself slow, waiting for that decision serializes the whole pipeline. Starting
the sub-query *in parallel with* the decision removes the wait — at the cost of
sometimes doing work for nothing.

## The latency math

Consider a query that always needs backend X (100 ms) and needs backend Y
(120 ms) only half the time, where deciding whether Y is needed costs 30 ms:

- **Sequential (decide first, then act):**
  `30 (decide) + 100 (X) + 0.5 × 120 (Y when needed) = 190 ms` on average.
- **Speculative (launch X and Y immediately, in parallel with the decision; drop
  Y's result if it turns out unneeded):**
  `max(100, 120) = 120 ms`, every time.

Speculation cuts average latency from **190 ms to 120 ms** — and also removes the
variance, since every query now takes the same 120 ms instead of branching. That
predictability matters as much as the average for hitting a latency target.

## What it costs

The speed is not free. Y runs *every* query but is only used half the time, so
**half of Y's executions are wasted compute**. Speculative fan-out trades
compute for latency: you burn extra backend calls to buy a faster, steadier
response. Whether that trade is worth it depends entirely on the relative price
of compute and latency — which is precisely the calculation Lesson 3.8 makes a
first-class budget. The more aggressive the speculation, the more you spend on
work you discard.

## Diffusion-style fan-out (where the field is going)

A newer direction, still maturing, pushes parallelism further: instead of firing
a fixed set of speculative sub-queries, *diffusion-style* fan-out launches many
candidate branches at once and iteratively refines or prunes them in parallel —
closer to how diffusion models denoise many possibilities simultaneously than to
a decision tree walked one branch at a time. Treat this as a signpost, not a
settled technique: the takeaway is that the frontier is moving toward *more*
parallel speculation, which only sharpens the central tension.

## The tension this sets up

Speculative and diffusion fan-out are fast *because* they are wasteful — they do
extra work to avoid waiting. Pushed to the limit, a router would launch
everything on every query: lowest latency, ruinous cost. That is the knife-edge
the afternoon resolves. The RL framing (Lesson 3.7) names the objective —
quality minus cost — and the cost budget (Lesson 3.8) enforces it, deciding how
much speculation a query actually earns.

## Ties to

- Motivates: cost-aware routing (Lesson 3.8).
