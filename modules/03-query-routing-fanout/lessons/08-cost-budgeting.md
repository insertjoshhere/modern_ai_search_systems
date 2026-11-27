# Lesson 3.8 — Cost & Latency Budgeting

**Tag:** [lab] · **Block:** Concept 2 → Lab 2 · **Day:** 3 — Learned Query Routing & Fan-Out

## Summary

Naive routing fans out eagerly and pays for lookups it never needed. This lesson
makes cost a first-class constraint: the router must hit a quality target while
staying under a latency/compute budget, choosing when an extra sub-query is
worth it. Learners add this budget to their router in Lab 2 and see the quality
held under the cap — the practical payoff of the RL framing.

## Ties to

- Builds on: routing-as-RL (Lesson 3.7) and speculative fan-out (Lesson 3.6).
- Lab: built hands-on in Lab 3.2.
