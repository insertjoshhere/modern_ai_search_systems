# Era 3 — Learned Query Routing & Fan-Out

> RL-trained query decomposition, multi-index routers, Mixture-of-Experts / tool
> routing, speculative fan-out: deciding *where* to look and splitting hard
> questions into parallel sub-queries.

**Teaching this?** See the [Day 3 lesson plan](./LESSON-PLAN.md) for a 9-to-5
timetable mapping these concepts onto two labs.

## Where this era sits in the arc

Era 2 made a single lookup smart. But real questions span sources — some facts
live in SQL, some in a vector store, some behind a web API — and some questions
need several lookups chained or run in parallel. The intelligence now moves into
the **router**: a policy that decides what to ask, where, and in what order.

## What it solved

- **Source selection:** dynamically choose SQL vs. vector vs. web/tool per
  (sub-)query.
- **Decomposition:** break a complex question into sub-questions that can run in
  parallel (fan-out) and be recombined.

## Where it hit a wall

- **Latency and compute waste:** naive routing fans out too eagerly and pays for
  lookups it doesn't need.
- **No recovery:** static pipelines can't react when an initial sub-query
  returns junk — they just pass the junk downstream.

This sets up Era 4, where a generative layer synthesizes and can *re-query* when
evidence is weak.

## Key concepts

- Routing as a decision policy; heuristic routers vs. learned routers.
- Query **decomposition** and sub-query planning.
- **Fan-out / scatter-gather** execution and result recombination.
- **Mixture-of-Experts** and tool routing as the same idea applied to models and
  APIs — with the historical arc from the 1991 origin through the 2017 sparse
  revival to frontier-scale models today.
- Speculative execution and when it pays off (and the same latency-hiding idea in
  LLM inference, e.g. speculative decoding).
- Framing routing as an RL problem: states, actions, reward (answer quality
  minus cost/latency), and how it is trained in practice (offline, log-driven).
- **LLM-era (2026) framing** throughout: LLM-driven decomposition, LLM
  recombination (and its failure modes), and LLM calls dominating the cost term.
- **The business lens:** cost-per-query × volume as a feature's unit economics,
  and the budget as the justification an AI engineer gives to stakeholders.

> **In the workplace.** This is where **observability & cost attribution** gets
> real: once a request fans out to several backends, you need to see which ones
> it hit, how long each took, and what each cost — otherwise a budget is
> unenforceable. Lab 3.2 already treats cost as a measured, budgeted quantity;
> attribution is what makes that budget stick. **Permissions** matter too: route
> only to sources the user is authorized to query. See
> [cross-cutting concerns](../../resources/cross-cutting-concerns.md).

## Labs

| Lab | Goal | Success criterion |
|-----|------|-------------------|
| 3.1 Decompose & fan-out | Split a multi-part question, route sub-queries to the right backend, run them in parallel | Recombined answer covers all sub-parts with the correct backend per sub-query |
| 3.2 Cost-aware routing | Add a latency/compute budget to the router | Meets a quality target under a budget cap |

Labs live in [`./labs/`](./labs).

## Readings

Mixture-of-Experts (Lesson 3.5):
- Jacobs, Jordan, Nowlan & Hinton, "Adaptive Mixtures of Local Experts" (*Neural
  Computation*, 1991) — the origin.
- Shazeer et al., "Outrageously Large Neural Networks: The Sparsely-Gated
  Mixture-of-Experts Layer" (2017) — the sparse revival behind modern LLM MoE.

Learned routing & cost–quality tradeoff (Lessons 3.1, 3.7, 3.8):
- [RouteLLM](https://lmsys.org/blog/2024-07-01-routellm) · ["Learning to Route
  LLMs with Preference Data," arXiv:2406.18665](https://arxiv.org/abs/2406.18665)
  · [code](https://github.com/lm-sys/routellm).
- Netflix tech blog — [recommendations as a contextual bandit / long-term
  reward](https://netflixtechblog.com/recommending-for-long-term-member-satisfaction-at-netflix-ac15cada49ef);
  [infra for contextual bandits and
  RL](https://netflixtechblog.com/ml-platform-meetup-infra-for-contextual-bandits-and-reinforcement-learning-4a90305948ef).
- [Cost-Aware Query Routing in RAG (arXiv:2606.02581)](https://arxiv.org/pdf/2606.02581.pdf).

Fan-out, latency & budgeting (Lessons 3.4, 3.6, 3.8):
- Dean & Barroso, ["The Tail at Scale" (CACM,
  2013)](https://cacm.acm.org/research/the-tail-at-scale/) — hedged/backup
  requests; [gRPC request hedging](https://grpc.io/docs/guides/request-hedging/).
- ["Efficient and Effective Tail Latency Minimization in Multi-Stage Retrieval
  Systems" (arXiv:1704.03970)](https://arxiv.org/pdf/1704.03970v2) — per-query
  performance budgets.
- Speculative decoding survey ([arXiv:2401.07851](https://arxiv.org/html/2401.07851v3))
  — the latency-hiding idea inside LLM inference.

> These support the methods taught here (bandit framing, hedging, per-query
> budgets); the `reward = quality − λ·cost` router with an explicit λ is the
> module's own synthesis rather than a direct quote from any one source. TODO:
> add a dedicated multi-hop QA / decomposition survey.

## Checkpoint

You can describe a query that must be decomposed, show how fan-out helps, and
explain the cost that makes naive fan-out a bad default.
