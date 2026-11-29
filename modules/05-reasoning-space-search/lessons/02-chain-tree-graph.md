# Lesson 5.2 — Chain / Tree / Graph of Thoughts

**Tag:** [lab] · **Block:** Concept 1 → Lab 1 · **Day:** 5 — Search in Reasoning Space

## Summary

Reasoning structures differ by how much they branch. A chain of thought is
linear; a tree branches into alternative lines and explores them; a graph lets
lines merge and reference each other. This lesson distinguishes the three and
explains when branching earns its cost, setting up the Tree-of-Thoughts search
learners build in Lab 1 to solve tasks that single-pass reasoning fails.

## Three structures, by how much they branch

Given the state-space view of Lesson 5.1, the obvious next question is *what shape*
the search takes. Three structures sit on a spectrum of branching:

**Chain of Thought — a line.** The model reasons one step after another, each
building on the last, to a single answer.

```
start → step → step → step → answer
```

This is ordinary step-by-step reasoning. It commits to one path; if an early step
is wrong, the whole chain is wrong — single-pass error propagation (Lesson 4.7)
in miniature. It explores nothing.

**Tree of Thoughts — branches.** At a step, generate *several* candidate next
thoughts, score them (Lesson 5.3), and expand the promising ones. The reasoning
becomes a tree of alternatives explored in parallel.

```
            ┌─ step A ─ …
start → step┤
            └─ step B ─ step B1
                        └─ step B2 ← best path found here
```

Now a bad branch is just one branch — the search can pursue a sibling instead.
This is the structure Lab 1 builds, and the one that solves tasks a chain cannot.

**Graph of Thoughts — branches that merge.** Lines of reasoning can *join*: two
partial results combine into one, or a later step references an earlier shared
sub-result instead of recomputing it.

```
step A ─┐
        ├─→ merged step → …
step B ─┘
```

Graphs fit problems that decompose into sub-parts which later recombine — an echo
of Day 3's decompose-and-recombine (Lesson 3.4), now over thoughts rather than
sub-queries. They are the most expressive and the most complex to orchestrate.

## When branching earns its cost

Branching is not free — a tree with branching factor `b` explored to depth `d`
visits up to `b^d` thoughts, each one a model call. That exponential is the whole
tension of the day. So match the structure to the problem:

- **Chain** when the path is largely forced — simple or linear problems where
  there is little to explore. Cheapest; often enough.
- **Tree** when the problem has genuine *dead ends and alternatives* — puzzles,
  planning, proofs — where committing early is the failure and exploring pays for
  itself.
- **Graph** when sub-results genuinely *recombine*, and the orchestration cost is
  worth avoiding recomputation.

The honest default is the cheapest structure that works: reach for a tree only
when a chain demonstrably fails, and a graph only when a tree's independent
branches are wastefully recomputing shared work. Lab 1 picks a task where a chain
*does* fail, so the tree's extra cost visibly buys a correct answer — which is the
only justification branching ever needs.

## Ties to

- Builds on: reasoning as search (Lesson 5.1).
- Lab: built hands-on in Lab 5.1.
