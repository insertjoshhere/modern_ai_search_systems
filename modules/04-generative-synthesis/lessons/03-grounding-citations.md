# Lesson 4.3 — Grounding & Citations

**Tag:** [lab] · **Block:** Concept 1 → Lab 1 · **Day:** 4 — Generative Synthesis & Grounded Answer Engines

## Summary

An answer is only trustworthy if you can check it. This lesson covers grounding:
tying each claim in the generated answer back to the specific retrieved span
that supports it, and emitting those citations so a reader can verify them. It is
what separates a grounded answer engine from a confident-sounding guess, and it
is the second half of what Lab 1 builds.

## Trust comes from checkability

A RAG pipeline (Lesson 4.1) can produce a fluent, correct-sounding answer that is
entirely made up — and from the outside, a grounded answer and a confident guess
look identical. The only thing that tells them apart is whether you can **check**
the answer against its sources. Grounding is what makes checking possible: it ties
every claim in the answer back to the specific retrieved span that supports it,
and emits those links as **citations** the reader can follow.

This is the difference between "the recommended reset time is 10 seconds" and "the
recommended reset time is 10 seconds [source: manual.pdf, p.4]." The first asks
for trust; the second earns it by pointing at verifiable evidence.

## Grounding vs. citation

Two related ideas, worth keeping distinct:

- **Grounding** is the *constraint*: the answer may assert only what the retrieved
  context supports. If the context does not contain it, the answer does not claim
  it (and says so). Grounding is about what goes *into* the answer.
- **Citation** is the *attribution*: each claim carries a pointer to the span that
  backs it. Citation is about making the grounding *visible and checkable*.

You can have grounding without citations (supported, but the reader can't verify)
and citations without grounding (pointers that don't actually support the claim —
the exact failure Lesson 4.9 measures as citation correctness). A trustworthy
answer engine needs both.

## How it's built

Grounding is enforced at two points:

1. **In the prompt (augment step).** The instruction tells the model to use only
   the supplied context, refuse when the answer isn't there, and mark each claim
   with the source it came from — e.g. tag chunks `[1]`, `[2]` and require the
   model to cite those tags inline.
2. **After generation (verification).** Don't just trust the model's own
   citations — check them. For each claimed span, confirm the cited chunk actually
   supports the claim. This post-check is what turns "the model said it cited
   sources" into "the citations are correct," and it is precisely what the
   faithfulness evaluation automates in Lab 2.

## The granularity question

How finely should claims map to sources? Too coarse (one citation for a whole
paragraph) and the reader cannot tell which sentence the source backs. Too fine
(a citation per clause) and the answer is unreadable. The practical target is
**one citation per distinct factual claim** — each checkable assertion points at
the span that supports it, no more and no less. That claim-level granularity is
also what makes the answer *evaluable*: you can score each claim independently
(Lesson 4.9), which you cannot do if citations are smeared across whole
paragraphs.

## What Lab 1 delivers

Lab 1 builds the full grounded answer: retrieve context, generate an answer that
draws only on that context, and attach a verifiable citation to every claim. The
success criterion is exactly the two halves of this lesson — the answer uses only
retrieved context (grounding), and every claim is cited (attribution) — which sets
up Lab 2 to measure whether both actually hold.

## Ties to

- Builds on: the RAG pipeline (Lesson 4.1).
- Lab: built hands-on in Lab 4.1; evaluated in Lab 4.2.
