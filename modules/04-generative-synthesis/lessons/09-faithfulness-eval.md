# Lesson 4.9 — Measuring Faithfulness

**Tag:** [lab] · **Block:** Concept 2 → Lab 2 · **Day:** 4 — Generative Synthesis & Grounded Answer Engines

## Summary

To trust an answer engine you have to measure whether its answers are actually
supported. This lesson covers the evaluation side: groundedness (is each claim
backed by a source?), answer relevance (does it address the question?), and
citation correctness (do the cited spans really support the claims?). Learners
build an evaluation in Lab 2 and confirm it catches a deliberately injected
hallucination — the success criterion that proves the measure works.

## Measuring what the eye can't

Lesson 4.8 argued that faithfulness is a separate axis from fluency and must be
*measured*, not assumed. This lesson builds the measurement. The trick is to stop
scoring the answer as one blob and instead **decompose it into individual claims**,
then check each claim against two things: the retrieved context (is it supported?)
and the question (is it relevant?). Claim-level scoring is what makes a vague
"seems trustworthy" into numbers you can threshold and test — and it is why
Lesson 4.3 insisted on claim-level citations in the first place.

## Three metrics

- **Groundedness** — what fraction of the answer's claims are actually supported
  by the retrieved context? This is the direct detector of hallucinated synthesis
  (Lesson 4.5): an unsupported claim is a hallucinated one.
- **Answer relevance** — does the answer address the question that was asked? A
  response can be perfectly grounded in the context and still dodge the question
  (grounded, but off-topic).
- **Citation correctness** — for each claim that cites a span, does that span
  really support the claim? This catches the "citations without grounding" failure
  from Lesson 4.3 — a pointer that looks like verification but doesn't hold up.

The three are independent, and you want all of them: groundedness without
relevance answers the wrong question faithfully; relevance without groundedness
is a fluent guess; good citations over ungrounded claims are decoration.

## Worked example

Take a four-claim answer and label each claim on two checks — is it supported by
the context, and does its citation actually back it:

| Claim | Supported by context? | Citation correct? |
|-------|----------------------|-------------------|
| 1 | yes | yes |
| 2 | yes | **no** — cites the wrong span |
| 3 | **no** — not in context | no |
| 4 | yes | yes |

Score it:

```
groundedness        = 3 supported / 4 claims   = 0.75
citation correctness = 2 correct   / 4 claims   = 0.50
```

**Claim 3 is a hallucination** — asserted but absent from the context — and
groundedness at 0.75 flags that one claim in four is unsupported. Claim 2 shows
why citation correctness is a *separate* metric: the claim is true and supported,
but it points at the wrong span, so a reader following the citation would not find
the support. A single blob score would have hidden both problems; claim-level
scoring surfaces them precisely.

## How the checks are run

Each check compares two texts for entailment — does the context support the
claim, does the cited span support the claim, does the answer address the query.
In practice this is done with an **LLM-as-judge** (prompt a model to rule on each
pair) or with entailment models, over a **deterministic test set** so the scores
are reproducible run to run. The judge must be reliable enough that a real
hallucination scores low — which is exactly what the lab verifies.

## The lab's success criterion

Lab 2 builds this evaluation and then does the crucial thing: it **injects a
known hallucination** into an otherwise-good answer and confirms the eval's
groundedness score drops enough to flag it. That planted failure is the test of
the test — a faithfulness metric that cannot catch a deliberate hallucination is
worthless, so catching it is the success criterion. It closes the module's loop:
Lesson 4.5 named the failure, 4.8 argued it must be measured, and here the
measurement is proven to work.

But measurement is not recovery. The eval *detects* an unfaithful answer; it does
not *fix* it. A single-pass pipeline (Lesson 4.7) can now be told it failed and
still has no way to try again — which is the wall the course carries into Day 5.

## Ties to

- Measures: grounding & citations (Lesson 4.3).
- Builds on: evaluation metrics (Lesson 1.5).
- Lab: built hands-on in Lab 4.2.
