# Lesson 3.7 — Routing as an RL Problem

**Tag:** [lecture] · **Block:** Concept 2 · **Day:** 3 — Learned Query Routing & Fan-Out

## Summary

A learned router can be framed as reinforcement learning: the state is the query
and what's been retrieved so far, the actions are which backend to call next,
and the reward is answer quality minus cost and latency. This lesson lays out
that framing and why it captures the real objective better than "always fan out"
or "always pick one source." It is the conceptual justification for the budget
the learner adds in Lab 2.

## Routing is a sequence of decisions under a trade-off

Lesson 3.1 called a router a *policy* — a function from state to action. That word
was a deliberate loan from **reinforcement learning (RL)**, the framework for
making sequential decisions that trade immediate cost against eventual payoff.
Routing fits it almost exactly, because a router does not make one choice; it
makes a series of them — call a backend, see what comes back, decide whether to
call another or stop — each conditioned on the last and all aimed at a good final
answer without overspending.

## The RL vocabulary, mapped to routing

| RL term | In a router |
|---------|-------------|
| **State** | The query plus everything retrieved so far |
| **Action** | Call a particular backend, decompose further, or **stop and answer** |
| **Policy** | The routing strategy: state → next action |
| **Reward** | Answer quality **minus** the cost and latency spent getting it |

The reward is where the framing earns its keep. Write it as:

```
reward = quality − λ · cost
```

`quality` measures how good the final answer is (using the Module 1 metrics —
nDCG, or task accuracy). `cost` sums the price of every action taken (backend
calls, latency, compute). `λ` (lambda) is the exchange rate — how many units of
quality one unit of cost is worth. Tuning `λ` slides the router from
cost-is-no-object to quality-barely-matters.

## Why this beats fixed strategies

The two naive policies are the two extremes of this reward, and both lose:

| Policy | quality | cost | reward (λ = 0.1) |
|--------|---------|------|------------------|
| Always one source | 0.70 | 1 | 0.70 − 0.10 = **0.60** |
| Fan out to 2 | 0.85 | 2 | 0.85 − 0.20 = **0.65** |
| Eager fan-out to 5 | 0.88 | 5 | 0.88 − 0.50 = **0.38** |

"Always pick one source" is cheap but leaves quality on the table (0.60). "Always
fan out" (the eager 5-way) buys almost no extra quality over fanning out to 2
(0.88 vs 0.85) at more than double the cost, and the reward *collapses* to 0.38.
The best policy here is neither extreme — fan out to 2, reward 0.65 — and crucially
that answer **depends on the query**: a simple lookup should stop at one source, a
genuinely multi-part question earns more fan-out. A fixed rule cannot adapt;
optimizing reward can.

## What the framing buys

Framing routing as RL does two things. It states the *real* objective — not "maximize
quality" and not "minimize cost" but the balance between them — in one equation
the router can actually optimize. And it justifies the next lesson: a cost budget
is just this reward made operational, a way to enforce "quality is worth having,
but only up to what it costs." You do not need a full RL training loop to benefit;
even a heuristic router improves the moment it is judged by `quality − λ · cost`
instead of quality alone. Lab 2 adds exactly that budget and shows quality holding
under the cap.

## Ties to

- Builds on: routing policy (Lesson 3.1).
- Feeds: cost-aware routing (Lesson 3.8).
