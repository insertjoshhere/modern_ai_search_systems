# Lesson 5.6 — Backtracking

**Tag:** [lab] · **Block:** Concept 2 → Lab 2 · **Day:** 5 — Search in Reasoning Space

## Summary

When a verifier rejects a reasoning path, the search shouldn't push on — it
should abandon the dead end and resume from an earlier promising state. This
lesson covers backtracking in reasoning search: how to recognize a dead end, how
to return to a prior node, and how this recovery directly answers Day 4's
single-pass error-propagation wall. Learners add backtracking to their verifier
in Lab 2.

## What a rejection should trigger

A verifier (Lesson 5.5) rejects a path. Now what? The naive reaction is to patch
forward — keep generating, try to fix the broken reasoning in place. That rarely
works, because the flaw is usually *upstream*: a wrong assumption several steps
back that everything since has been built on. Pushing on just builds more on a
bad foundation.

**Backtracking** is the disciplined alternative: abandon the dead end, return to
an earlier promising state, and expand a *different* branch from there. It is the
move that makes a tree a search rather than a collection of doomed chains — the
same `return-to-a-prior-node` step that powers every classic backtracking search
(the N-queens solver, a SAT solver, a maze walker hitting a wall).

## The three moving parts

1. **Recognize the dead end.** The trigger is a verifier verdict or a scorer that
   has collapsed — the current branch violates a constraint, fails a test, or has
   stalled with no promising continuation.
2. **Return to a prior state.** Because the search kept the tree (or a stack of
   prior states), it can jump back to an earlier node that still looked promising
   — not restart from scratch. The work above the failure point is preserved; only
   the bad subtree is discarded.
3. **Resume down a different branch.** Expand an alternative from the restored
   node — a sibling thought the search had deprioritized but not deleted. If that
   also dies, backtrack again, further up if needed.

This requires *memory* of the search so far, which is exactly what the tree
structure (Lesson 5.2) provides. A plain chain has nothing to return to — another
reason the chain cannot recover.

## This is the answer to Day 4's wall

Day 4 ended on single-pass error propagation (Lesson 4.7): a one-way pipeline has
no edge that sends the process back, so an early mistake flows straight to the
answer. Backtracking *is* that missing edge. Put plainly:

- **Single-pass:** make a mistake → carry it to the end → wrong answer.
- **Search with backtracking:** make a mistake → verifier catches it → return to
  before the mistake → try a different path → recover.

The structural limitation Day 4 named is not fixed by a better model; it is fixed
by a better *shape*, and backtracking is the shape. The ability to be wrong,
notice, and recover is precisely what a single forward pass can never have and
what reasoning-as-search finally delivers.

## The cost it introduces

Backtracking is not free: every abandoned branch was compute spent on a path that
led nowhere, and an undisciplined search can thrash — backtrack, retry, backtrack
again — exploring far too much. That is why it cannot stand alone. It needs a
*bound*: a budget on how much to explore and a rule for when to stop and accept
the best answer found so far. That bound is Lesson 5.7, and together with the
verifier (5.5) it completes the Lab 2 search: reject wrong branches, recover a
correct one, and stay under a compute cap.

## Ties to

- Triggered by: verifiers (Lesson 5.5).
- Answers: Day 4 single-pass error propagation (Lesson 4.7).
- Lab: built hands-on in Lab 5.2.
