# Lesson 1.7 — PageRank

**Tag:** [lab] · **Block:** Concept 2 → Lab 2 · **Day:** 1 — Lexical & Link-Graph Search

## Summary

PageRank scores a page's authority as the probability that a "random surfer"
following links lands on it. This lesson covers the random-surfer model, the
damping factor (the chance the surfer jumps to a random page), and how dangling
nodes (pages with no outlinks) are handled. It is the first time the week treats
*structure* rather than *text* as the signal, and it leads straight into
computing the scores by iteration.

## Ties to

- Builds on: the link graph (Lesson 1.6).
- Lab: built hands-on in Lab 1.2.
- Paired with: power iteration (Lesson 1.8).
