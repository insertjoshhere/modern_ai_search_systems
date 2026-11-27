# Lesson 3.6 — Speculative & Diffusion Fan-Out

**Tag:** [lecture] · **Block:** Concept 2 · **Day:** 3 — Learned Query Routing & Fan-Out

## Summary

Sometimes it pays to launch work before you're sure you need it. This lesson
covers speculative fan-out — issuing extra sub-queries early and discarding the
ones that turn out unneeded, trading compute for latency — and touches on
diffusion-style parallel fan-out as a direction the field is exploring. It sets
up the tension the afternoon resolves: aggressive fan-out is fast but wasteful,
which is exactly what a cost budget has to tame.

## Ties to

- Motivates: cost-aware routing (Lesson 3.8).
