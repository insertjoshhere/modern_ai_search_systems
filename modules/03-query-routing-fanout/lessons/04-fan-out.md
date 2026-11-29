# Lesson 3.4 — Fan-Out & Recombination

**Tag:** [lab] · **Block:** Concept 1 → Lab 1 · **Day:** 3 — Learned Query Routing & Fan-Out

## Summary

Once a question is decomposed, its sub-queries can run in parallel — a
scatter-gather or fan-out pattern — and their results must be recombined into a
single coherent answer. This lesson covers how fan-out cuts latency for
multi-part questions and the often-overlooked recombination step, where partial
results are merged and conflicts resolved. Together with decomposition and
source selection, it completes the core router built in Lab 1.

## Scatter, then gather

Decomposition (Lesson 3.3) produces independent sub-questions; fan-out runs them.
The pattern is **scatter-gather**:

```
                 ┌─▶ sub-query A ─▶ backend ─┐
query ─▶ split ──┼─▶ sub-query B ─▶ backend ─┼─▶ recombine ─▶ answer
                 └─▶ sub-query C ─▶ backend ─┘
         (scatter, in parallel)                (gather)
```

Because independent sub-queries don't depend on one another, they run *at the
same time*. The latency win is the headline: instead of paying for each lookup
end to end, you pay for the slowest one.

## The latency math

Say a question splits into three sub-queries taking 80, 120, and 60 ms:

- **Sequential:** `80 + 120 + 60 = 260 ms` — each waits for the last.
- **Parallel fan-out:** `max(80, 120, 60) = 120 ms` — all at once, bounded by the
  slowest.

Fan-out turns a *sum* of latencies into a *max*. The more parts a question has,
the bigger the win — which is exactly why multi-part questions are the ones worth
decomposing. (Dependent, multi-hop steps can't be parallelized this way; they
must run in order, which is why the plan's structure from Lesson 3.3 decides how
much fan-out can help.)

## Recombination: the overlooked half

Firing sub-queries is the easy part. Merging their results into one coherent,
correct answer is where fan-out systems actually fail, and it gets far less
attention than it deserves. What recombination has to handle:

- **Aggregation.** Combine partial answers in the right shape — a list to union, a
  set of values to compare, numbers to sum. ("Compare populations of France,
  Japan, Brazil" gathers three numbers, then ranks them.)
- **Conflict resolution.** Two backends disagree — the web says one figure, the
  database another. Something must decide: prefer the more authoritative or more
  recent source, or surface the disagreement rather than silently picking one.
- **Ordering and dependency.** For multi-hop plans, feed each hop's answer into
  the next; recombination is interleaved with execution, not a single final step.
- **Partial failure.** One sub-query times out or returns nothing. Answer with
  what came back and flag the gap, rather than failing the whole query.

The guiding rule: **recombination must preserve the structure of the original
question.** If the question asked for a comparison, the answer compares; if it
asked for a total, the parts sum. A fan-out that retrieves all the right pieces
and then merges them wrongly is still a wrong answer — the pieces were necessary,
not sufficient.

## Completing the Lab 1 router

Decomposition (3.3), source selection (3.2), and fan-out with recombination (here)
are the three moving parts of the router built in Lab 1: split the question, send
each piece to the right backend, run them in parallel, and stitch the results
back into one answer that matches what was asked.

## Ties to

- Builds on: decomposition (Lesson 3.3) and source selection (Lesson 3.2).
- Lab: built hands-on in Lab 3.1.
