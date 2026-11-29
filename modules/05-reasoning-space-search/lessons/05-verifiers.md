# Lesson 5.5 — Verifiers

**Tag:** [lab] · **Block:** Concept 2 → Lab 2 · **Day:** 5 — Search in Reasoning Space

## Summary

Searching over reasoning only helps if you can tell good branches from bad ones.
A verifier scores a candidate step or answer — it might be a programmatic check,
a unit test, a self-consistency vote, or a learned reward model. This lesson
surveys those verifier types and the trade-offs between them (cheap and exact
vs. broad but fallible), setting up the programmatic verifier learners wire into
their search in Lab 2.

## Search is only as good as its judge

Branching explores many paths; something has to decide which ones are *right*. A
scorer (Lesson 5.3) ranks partial thoughts by promise, but promise is a guess. A
**verifier** makes the harder call on a completed step or answer: is this actually
correct? Every part of reasoning search depends on it — expansion follows the
verifier's judgment, and backtracking (Lesson 5.6) fires when the verifier rejects
a path. A search with a bad verifier is worse than no search: it spends compute
confidently pursuing wrong answers.

## Four kinds of verifier

They trade off along one axis — **cheap-and-exact-but-narrow** versus
**broad-but-fallible**:

| Verifier | How it judges | Exact? | Scope |
|----------|---------------|--------|-------|
| **Programmatic check** | Run code / check a constraint (does the solution satisfy the equation? is the JSON valid?) | Yes | Narrow — only where a rule exists |
| **Unit tests** | Execute generated code against test cases | Yes, on the tests | Code with tests |
| **Self-consistency vote** | Sample many chains, take the majority (Lesson 5.4) | No | Any task, but only if p > 0.5 |
| **Learned reward model** | A trained model scores correctness | No | Broad — even fuzzy tasks |

The spectrum: a programmatic check is *ground truth* where it applies (a passing
test does not lie) but exists only for problems with a checkable structure. A
learned reward model works on open-ended tasks with no crisp rule but can be
fooled — and a search that *optimizes against* a fallible verifier will find its
blind spots (reward hacking). The two error modes matter differently:

- **A false negative** (rejecting a correct path) wastes work and may discard the
  answer.
- **A false positive** (accepting a wrong path) is worse — it ends the search on a
  confident wrong answer, defeating the entire point of searching.

Prefer the most exact verifier the problem allows, and distrust a verifier the
search is allowed to game.

## Why verifiable tasks are special

This lesson quietly explains why math, code, and logic dominate reasoning-model
demos: they come with **cheap, exact, automatic verifiers**. You can *run* the
code, *check* the proof, *evaluate* the equation. That free ground-truth signal is
what makes aggressive search safe — you can expand thousands of branches and trust
the verifier to keep only correct ones. Tasks without a crisp verifier (is this
essay good? is this diagnosis right?) are exactly where reasoning search is
hardest, because the judge itself becomes unreliable. The presence or absence of a
good verifier is the single biggest predictor of whether test-time search helps —
and it is the hinge for RLVR (Lesson 5.8), which turns a verifier into a *training*
signal.

## What Lab 2 wires in

Lab 2 uses a **programmatic verifier** — the cheap, exact kind — so the search has
trustworthy ground truth to reject wrong branches against. That reliable signal is
the precondition for the backtracking (Lesson 5.6) and the bounded budget
(Lesson 5.7) built on top of it: you can only safely abandon a path if you trust
the verdict that condemned it. The instructor note that "verifier design is the
crux" is this lesson's whole point — get the judge right and the search works; get
it wrong and more search only amplifies the error.

## Ties to

- Guides: Tree-of-Thoughts expansion (Lesson 5.2) and backtracking (Lesson 5.6).
- Lab: built hands-on in Lab 5.2.
