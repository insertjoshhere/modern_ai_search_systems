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

## Recombination in code

Each job above is a small function over the gathered results. A sub-answer carries
its value, which backend produced it, and whether it succeeded:

```python
from dataclasses import dataclass

@dataclass
class Result:
    value: object        # the sub-answer
    source: str          # "web" | "sql" | ...
    ok: bool = True      # False if the sub-query failed
```

**Aggregation** — preserve the question's shape; a comparison ranks:

```python
def recombine_compare(results: list[Result]) -> list:
    vals = [(r.source, r.value) for r in results if r.ok]
    return sorted(vals, key=lambda x: x[1])      # cheapest / smallest first
```

**Conflict resolution** — when sources disagree, prefer the more authoritative
one but surface the disagreement instead of hiding it:

```python
TRUST = {"sql": 2, "web": 1}                     # authority ranking

def resolve(results: list[Result]):
    vals = {r.value for r in results if r.ok}
    if len(vals) == 1:
        return results[0].value                  # agreement, done
    best = max((r for r in results if r.ok), key=lambda r: TRUST[r.source])
    return {"value": best.value,
            "conflict": [(r.source, r.value) for r in results]}
```

**Ordering / dependency** — multi-hop can't parallelize; feed each hop into the
next (recombination interleaved with execution):

```python
def run_chain(hops, backends):
    answer = None
    for hop in hops:
        q = hop.fill(answer)                     # {prev} -> previous answer
        answer = backends[hop.backend](q)
    return answer
```

**Partial failure** — answer with what came back and flag the gap, don't fail the
whole query:

```python
def recombine_safe(results: list[Result]):
    good    = [r for r in results if r.ok]
    missing = [r.source for r in results if not r.ok]
    return {"answer": [r.value for r in good],
            "incomplete": missing or None}       # surface the gap
```

Put together, recombination is just the *gather* half of scatter-gather:

```python
results = run_parallel(sub_queries)              # scatter (fan-out)
answer  = recombine_compare(results)             # gather  (recombination)
```

These are **illustrative, not production** — real aggregation and conflict
resolution are far richer, and `run_parallel` is left a black box because the
async mechanics are not what recombination is about. What each snippet does encode
is the guiding rule below: `recombine_compare` ranks because the question
compared, `recombine_safe` degrades instead of failing, and `resolve` surfaces a
conflict rather than silently picking a side.

## Recombination with an LLM (2026)

The common move now is to skip most of that merge code: feed the sub-answers to a
language model and let it compose the final answer. For much of the work this is a
real win — but it shifts the burden rather than removing it.

**What the LLM makes easy:**

- **Aggregation and phrasing.** Turning fragments into one coherent, fluent
  answer — list, comparison, or prose — is exactly what a model is good at, and it
  beats hand-written formatting. (This is Module 4's synthesis job.)
- **Ordering / multi-hop stitching.** It weaves sequential results into readable
  output without bespoke templates.

**What it makes *more* dangerous:**

- **Silent conflict resolution.** Given two disagreeing figures, the model emits
  one smooth answer and hides the disagreement — the opposite of `resolve()`,
  which surfaces it. A visible problem becomes an invisible one.
- **Hidden partial failure.** With a piece missing, the model writes a
  confident, complete-*sounding* answer around the gap — or fills it from
  parametric memory (hallucinates) instead of flagging it like `recombine_safe()`.
- **No structural guarantee.** Nothing forces a sum to actually sum or "cheapest"
  to actually rank lowest. Usually right, not *verifiably* right.
- **Cost, latency, non-determinism.** A code merge is free, instant, and
  reproducible; an LLM step adds a call (the cost 3.8 budgets) and may merge the
  same inputs differently twice.

So LLMs shifted recombination from *writing merge logic* to *supervising a model
that merges*: composition got easy, the **trust burden got bigger**. The snippets
above don't become obsolete — they become **guardrails around the LLM**: keep
`ok`/`missing` so you can detect the gap it would smooth over, keep source and
authority metadata to catch a silently resolved conflict, and verify the output
matches the question's required shape. The pattern is **"LLM composes, code
checks,"** not "feed it in and trust it." (A trend statement, not a measured
share.)

### When a custom (non-LLM) recombiner is the better call

Reach for structured merge code — not a model — when the merge must be *trusted*
more than it must be *fluent*:

- **Exact numeric or financial aggregation.** Sums, counts, totals, balances —
  anywhere an approximate answer is a wrong answer. Compute in code; let the LLM
  only phrase the verified number.
- **Auditability and determinism.** Regulated or safety-critical settings where
  you must explain *why* this answer, and get the same output for the same inputs
  every time.
- **Conflicts with a real authority rule.** When "the database wins over the web"
  (or "most recent wins") is a hard policy, encode it — don't leave it to a
  model's judgment.
- **Tight latency or cost budgets.** High-QPS or cheap-per-query paths where an
  extra model call per request is not affordable (Lesson 3.8).
- **Failures that must be visible.** When a missing piece has to raise or flag,
  not be smoothed over — SLAs, correctness-critical pipelines.

The sweet spot in practice is the hybrid: **structured code for the parts that
must be correct and visible, an LLM for the parts that must be fluent and
flexible.**

## Completing the Lab 1 router

Decomposition (3.3), source selection (3.2), and fan-out with recombination (here)
are the three moving parts of the router built in Lab 1: split the question, send
each piece to the right backend, run them in parallel, and stitch the results
back into one answer that matches what was asked.

## Ties to

- Builds on: decomposition (Lesson 3.3) and source selection (Lesson 3.2).
- Lab: built hands-on in Lab 3.1.
