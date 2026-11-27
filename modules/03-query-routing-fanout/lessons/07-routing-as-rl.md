# Lesson 3.7 — Routing as an RL Problem

**Tag:** [lecture] · **Block:** Concept 2 · **Day:** 3 — Learned Query Routing & Fan-Out

## Summary

A learned router can be framed as reinforcement learning: the state is the query
and what's been retrieved so far, the actions are which backend to call next,
and the reward is answer quality minus cost and latency. This lesson lays out
that framing and why it captures the real objective better than "always fan out"
or "always pick one source." It is the conceptual justification for the budget
the learner adds in Lab 2.

## Ties to

- Builds on: routing policy (Lesson 3.1).
- Feeds: cost-aware routing (Lesson 3.8).
