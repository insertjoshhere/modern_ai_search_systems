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

## Techniques for decomposing

There is no single way to split a query. The common techniques trade off along
the same axes as everything else in this module — cheap-but-brittle vs.
flexible-but-unreliable, and decide-up-front vs. adapt-as-you-go.

**By how the split is produced:**

- **Rule / pattern-based** — split on explicit structure: conjunctions ("and"),
  enumerations, comparative phrasing ("compare X, Y, Z"). Cheap and predictable,
  but breaks on anything not syntactically obvious — the heuristic analogue from
  Lessons 3.1–3.2.

  ```
  "population of France and Japan"  --split on "and"-->  pop(France) ; pop(Japan)
  ```

- **LLM-prompted** — ask a model to rewrite the query into sub-questions. The
  dominant modern method: it handles implicit structure, but can hallucinate
  sub-questions, over-split, or miss a dependency.

  ```
  "Is the iPhone 17 a good deal?"  --model-->  price? · specs vs. iPhone 16? ·
                                               reviews? · current discounts?
  ```
  (Note how "good deal" had no explicit structure for a rule to split on.)

**By reasoning strategy (names students will meet in the literature):**

- **Least-to-most** — break the query into an ordered chain of increasingly
  complex sub-problems and solve them in sequence, each using prior answers. Maps
  directly onto the dependent / multi-hop case below.

  ```
  "How many years was the longest-reigning monarch on the throne?"
    1. Who is the longest-reigning monarch?        -> Louis XIV
    2. How long did {1} reign?                     -> 72 years
  ```

- **Self-ask / chain-of-thought** — the model explicitly poses and answers
  intermediate sub-questions before the final one.

  ```
  Q: "Who was older when they died, Einstein or Newton?"
    Follow-up: age at death of Einstein? -> 76
    Follow-up: age at death of Newton?   -> 84
    So: Newton.
  ```

- **ReAct-style interleaving** — don't plan the whole split up front; alternate
  reason → retrieve → reason, letting each retrieval shape the next sub-question.

  ```
  Thought: I need the CEO first.  -> Act: search "Acme CEO"   -> "Jane Doe"
  Thought: now her start date.    -> Act: search "Jane Doe Acme start" -> 2021
  (the second search could not be written until the first returned)
  ```

**By when the structure is decided:**

- **Static / plan-first** — produce the full dependency graph up front, then
  execute it. This is what the rest of this lesson describes.

  ```
  plan = [pop(France), pop(Japan), pop(Brazil)] ; then compare   # decided before any lookup runs
  ```

- **Dynamic / interleaved** — grow the plan as answers arrive (ReAct, iterative
  retrieval). Better for multi-hop questions where you cannot even *phrase* the
  next sub-question until the current one resolves.

  ```
  ask hop 1 -> read answer -> decide hop 2 from it -> ...            # plan grows as answers land
  ```

The independent-vs-dependent structure below is the *output* of decomposition;
these are the *methods* that produce it.

## Why keywords aren't enough (and where this is heading)

The structure you need to split on usually isn't in the surface tokens at all,
which is why rule/keyword decomposition hits a ceiling fast:

- **Intent without keywords.** "Is the iPhone 17 a good deal?" has no "and", no
  list, no comparative marker — yet it splits into price, specs, reviews, and
  discounts. Those sub-questions come from *knowing what "good deal" implies*, not
  from any token in the query.
- **The same word, different splits.** "and" separates two sub-questions in
  "population of France *and* Japan" but splits nothing in "research *and*
  development spending." A keyword rule cannot tell them apart.
- **Invisible dependencies.** "Capital of the country that won the 2022 World Cup"
  contains no token announcing "this is two ordered hops." The dependency is
  semantic — you only know the country is unknown by understanding the sentence.
- **Paraphrase explosion.** The same decomposable question arrives a thousand
  ways; rules enumerate surface forms and there are always more forms than rules —
  the same open-world brittleness that sinks heuristic source selection in 3.2.

The common thread: decomposition needs *meaning and implied structure*, and
keywords only expose surface form — the same reason embeddings beat keyword
matching for retrieval in Module 2.

So **as of 2026 the dominant approach is LLM-driven and agentic**: the model does
the splitting, and increasingly does it *dynamically* — interleaving reasoning
with retrieval (ReAct-style), growing the plan as answers arrive rather than
fixing it up front. The named techniques above (least-to-most, self-ask, CoT)
have mostly been absorbed as *behaviors inside* that loop rather than competing
methods. (This is a statement about the direction of the field, not a measured
share of systems.)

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
