# Lesson 3.3 — Query Decomposition

**Tag:** [lab] · **Block:** Concept 1 → Lab 1 · **Day:** 3 — Learned Query Routing & Fan-Out

## Summary

A single similarity lookup can't answer a question that has several parts or
needs facts chained together. This lesson covers decomposition: breaking a
complex query into smaller, independently answerable sub-questions, and planning
how they relate. Good decomposition is what makes multi-hop questions tractable
and is the setup for running those sub-questions in parallel.

## Why one lookup isn't enough

A similarity search (Day 2) finds documents close to the *whole* query at once.
That works when the answer lives in one place. It breaks when a question has
several parts, or chains facts together:

> "Which of the three largest US cities has the cheapest average one-bedroom
> rent, and how does that compare to the national median?"

No single document is "close" to all of that. The question bundles a lookup (the
three largest cities), three more lookups (rent in each), a comparison (the
cheapest), another lookup (national median), and a final comparison. Embed it
whole and you match documents that are vaguely about cities and rent — never the
specific chain the answer needs.

**Decomposition** breaks the question into smaller sub-questions, each of which
*can* be answered by one lookup or tool call.

## Independent vs. dependent sub-questions

The structure of a decomposition matters as much as the pieces, because it
decides what can run in parallel:

- **Independent (parallel).** Sub-questions that don't need each other's answers:

  ```
  Q: "Compare the populations of France, Japan, and Brazil."
    → pop(France)   pop(Japan)   pop(Brazil)     [all at once]
  ```
  These fan out simultaneously (Lesson 3.4) — the whole point of splitting.

- **Dependent (sequential / multi-hop).** A sub-question needs an earlier answer
  before it can even be *asked*:

  ```
  Q: "What is the capital of the country that won the 2022 World Cup?"
    → hop 1: who won the 2022 World Cup?        → Argentina
    → hop 2: capital of {answer}?               → Buenos Aires
  ```
  Hop 2 cannot start until hop 1 resolves — the output of one is the input to the
  next. This is a **multi-hop** question, and it is why decomposition has to
  produce a *plan* (a small dependency graph), not just a flat list.

Most real questions mix both: some branches run in parallel, others chain. A good
decomposer identifies the dependencies so independent work parallelizes and
dependent work is correctly ordered.

## What makes a decomposition good

- **Each sub-question is answerable alone** — concrete enough for one backend to
  resolve (ties straight into source selection, Lesson 3.2).
- **The parts actually recompose** — answering all sub-questions must be enough to
  answer the original. Missing a part means a confidently incomplete answer.
- **It stops splitting in time.** Over-decomposition explodes the sub-query count,
  and each one costs a call — the exact pressure the cost budget (Lesson 3.8)
  controls. Lab 1 caps sub-query count for this reason.

Decomposition turns an unanswerable blob into a plan of answerable pieces. The
next lesson runs that plan — parallel where it can, in order where it must — and
stitches the answers back together.

## Ties to

- Builds on: routing policy (Lesson 3.1).
- Feeds: fan-out (Lesson 3.4); built in Lab 3.1.
