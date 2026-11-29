# Lesson 1.8 — Power Iteration & Convergence

**Tag:** [lab] · **Block:** Concept 2 → Lab 2 · **Day:** 1 — Lexical & Link-Graph Search

## Summary

PageRank is defined as a stationary distribution; power iteration is how we
actually compute it. This lesson shows how repeatedly applying the transition
step converges to stable scores, what "convergence" means in practice, and how
many iterations a small graph needs. Learners verify their computed scores
against hand-worked values on a toy graph, which makes the otherwise abstract
fixed-point idea tangible.

## From definition to computation

Lesson 1.7 defined PageRank as the vector `r` satisfying

```
r = d · M · r + (1 - d)/N · 1
```

That is a fixed-point equation: `r` appears on both sides. We could solve it
directly as a linear system `(I − d·M)·r = (1−d)/N·1`, and for four pages that is
fine. For billions of pages it is hopeless — the matrix is far too large to
invert. **Power iteration** sidesteps the inversion entirely: start with a guess
and keep applying the right-hand side until the vector stops moving.

```
r₀ = uniform (every page 1/N)
repeat:
    r_{k+1} = d · M · r_k + (1 - d)/N · 1
until  ‖r_{k+1} − r_k‖ < tolerance
```

Each step is one sparse matrix–vector product. `M` has one nonzero per link, so a
step costs work proportional to the number of *links*, not the number of pages
squared. That is what makes the method scale to the real web.

## Why it converges

The update is a contraction: each pass multiplies the *error* (the gap between
the current vector and the true answer) by roughly the damping factor's share of
the graph's structure, so the distance to the fixed point shrinks by a near-
constant ratio every step. Geometric decay like that reaches any fixed tolerance
in a number of steps that grows only *logarithmically* — halve the tolerance and
you pay a handful more iterations, not double.

Two facts make the fixed point worth converging to:

- **It exists and is unique.** The damping term makes the walk ergodic (every
  page is reachable from every other, via a jump if nothing else), and an ergodic
  Markov chain has exactly one stationary distribution. So power iteration cannot
  land on the "wrong" answer — there is only one.
- **The starting guess does not matter.** Uniform is convenient, but any
  probability vector converges to the same `r`. The starting point only affects
  *how many* steps you need, not *where* you end up.

The damping factor also sets the speed: convergence rate scales with `d`, so the
common `d = 0.85` converges faster than a link-trusting `d = 0.95`. Trusting the
link structure more costs iterations.

## Watching it converge

Reuse the four-page graph from Lesson 1.7 (`A → B,C`; `B → C`; `C → A,D`;
`D → A`). Measure the change between successive steps with the L1 norm (sum of
absolute differences) and watch it fall:

| Step | L1 change from previous |
|------|-------------------------|
| 1 | 0.425000 |
| 2 | 0.180625 |
| 3 | 0.076766 |
| 4 | 0.032625 |
| 5 | 0.013866 |
| 6 | 0.005893 |
| 7 | 0.002505 |
| 8 | 0.001064 |
| … | … |
| 11 | 0.000082 |
| 14 | 0.000006 |

Each step shrinks the change by a near-constant factor (about 0.42 here), the
signature of geometric convergence. Crossing a `1e-4` tolerance takes 11 steps;
tightening to `1e-6` takes only 14. That slow growth in iterations as the
tolerance tightens is the whole reason the method is practical. This is the table
learners reproduce in Lab 1.2 and check against the hand-worked `r∞` from the
previous lesson.

## Convergence in practice

- **Tolerance, not perfection.** You stop when the vector stops moving
  meaningfully, not when it is exactly stationary. Typical web-scale runs use an
  L1 tolerance around `1e-6` and finish in a few dozen iterations regardless of
  graph size — the iteration count depends on `d` and graph structure, not on `N`.
- **Ranking order settles first.** The *order* of the top pages usually locks in
  several iterations before the *values* stop drifting. If you only need a
  ranking, you can often stop earlier than a value-based tolerance suggests.
- **Normalize if mass leaks.** With dangling nodes handled (Lesson 1.7) the vector
  stays summed to 1 automatically; a cheap safeguard is to renormalize each step
  so small numerical drift cannot accumulate.

## Aside: Personalized PageRank (a lecture example)

Once power iteration is in hand, one small change opens up a whole family of
applications. In plain PageRank the random surfer teleports to a *uniform* random
page. **Personalized PageRank** simply changes that teleport target: instead of
jumping anywhere, the surfer jumps back to a chosen seed (or set of seeds). Same
iteration, same convergence — only the teleport vector `p` changes from uniform
to concentrated. The result is an *ego-centric* authority score: "who is closest
and most structurally connected to this seed?" rather than "who is important
globally?"

A nice example to motivate it: a **"Works With" ranker**. Model people as nodes
and weighted interactions as edges — PR reviews, shared standups, co-authored
docs, incident triage — with recent or higher-signal interactions weighted more.
Seed the teleport vector on one person (say Alice) and run power iteration, and
the top-ranked nodes are Alice's most structurally central collaborators. Those
ranked peers (with the edge reasons that connect them) can then be fed into an
LLM prompt or a routing step — for reviewer suggestions, escalation routing, or
context selection.

This is the two-layer pattern from Lesson 1.7 in miniature: **the graph selects
and ranks candidates cheaply; the LLM consumes that ranked set.** It also previews
later modules, where graph/retrieval signals feed routing (Module 3) and
generative synthesis (Module 4).

Two caveats worth stating if this comes up in lecture:

- **Normalize the right axis.** Rank flows along each node's *outgoing* edges, so
  you normalize each source node's out-weights (its row), not a column. Dangling
  nodes (no out-edges) redistribute their mass via the teleport vector `p`, just
  as in plain PageRank.
- **Collaboration graphs are near-symmetric.** Unlike web links, "Alice works
  with Bob" usually implies the reverse edge too. On a near-undirected graph,
  Personalized PageRank leans toward high-degree central nodes, so it behaves
  closer to weighted centrality than the asymmetric-authority story on the web.
  That is fine — just name it so the result isn't mistaken for something subtler.

## Ties to

- Computes: PageRank (Lesson 1.7).
- Lab: built hands-on in Lab 1.2.
