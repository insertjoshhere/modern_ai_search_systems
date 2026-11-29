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

## What this means in search

The equation is abstract until you say what each term physically *is* in a running
search system:

- **quality** — the relevance or usefulness of the final answer: the Module 1
  metrics (nDCG@k, recall@k, MRR) against relevance judgments for classic
  retrieval, or answer correctness for a RAG system. The catch: you rarely have
  this signal *at request time*. Offline you have labels; online you proxy it with
  clicks, dwell time, reformulation rate, or thumbs up/down. So `quality` in the
  reward is usually an **estimate or a delayed signal** — which is exactly why
  this is an RL/bandit problem and not a lookup.
- **cost** — everything a query spends, across three units that don't share a
  scale: **money** (a paid web-search API call, an LLM rerank or synthesis call,
  billed per request or token), **latency** (the wall-clock the user waits — the
  p99 tail from 3.6), and **compute** (your own serving load: ANN search over a
  large index, a cross-encoder rerank pass, GPU time). In practice you normalize
  these into one `cost` term, which is itself a modeling choice. This is why the
  backend you pick in 3.2 has a direct cost consequence here.
- **λ** — the product dial for *what a good answer is worth here*. High λ (cost
  matters) fits a free consumer search box at massive QPS, where a fraction of a
  cent times billions of queries is real money, so route conservatively. Low λ
  (quality dominates) fits legal, medical, or enterprise search, where a wrong
  answer costs far more than compute, so fan out and rerank freely. Same router,
  same equation — λ encodes the business decision.

**One query, priced out.** Take *"best noise-cancelling headphones under $300"*:

| Route | quality | cost (real actions) |
|-------|---------|---------------------|
| Vector index only | 0.70 | one cheap lookup |
| + web API (fresh prices/reviews) | 0.85 | lookup + a paid web call + more latency |
| + LLM rerank / synthesis | 0.88 | all the above + an expensive model call |

With a high λ (consumer scale) the middle row wins; with a low λ (the answer must
be right) the full stack is worth it. That is the 0.60 / 0.65 / 0.38 table below,
but with every number traced to an actual backend call.

So the one-line answer: in search, `quality` is your relevance/answer metric
(often only estimated at runtime), `cost` is the money + latency + compute each
backend call burns, and `λ` is the product's dial for how much a better answer is
worth — making the reward literally *"was fanning out to that extra source worth
what it cost me."*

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

## The same equation, different λ: reading the industry

The reward formula is a lens for the whole industry. Different operators run the
*same* equation but sit at very different points on λ, and the position is driven
by two numbers: **cost per query × query volume** on one side, **cost of a
wrong or slow answer** on the other. λ is high when the first dominates, low when
the second does.

| Operator type (archetype) | query volume | cost of a wrong answer | ⇒ λ | resulting policy |
|---|---|---|---|---|
| **Free consumer search** (e.g. Google web search, a free chatbot tier) | enormous | low–moderate | **high** | route conservatively, lean on cheap cached/lexical paths, reserve expensive rerank/large-model synthesis for queries that need it |
| **Paid assistant** (e.g. Claude, ChatGPT on a subscription/API) | moderate | moderate | **mid** | adaptive model routing — cheap model for easy turns, frontier model for hard ones; more spend per query because the user paid and expects quality |
| **High-stakes / low-volume** (military, medical, legal, intelligence) | small | catastrophic | **low** | fan out widely, cross-check sources, run expensive verification and multiple models, escalate to a human; compute is a rounding error against the cost of being wrong |

The through-line: it is one reward equation and only two numbers move. Volume
makes per-query cost enormous in aggregate (pushing λ up); a catastrophic
cost-of-error dwarfs the compute term (pulling λ down); willingness-to-pay sits in
between. The formula is not academic — it is what quietly separates how a free
search box and a defense-grade analysis tool behave on the very same query.

Two cautions so this is not over-read:

- **λ is not one global constant, even within a company.** It is set per surface
  and often per query. Google can run high-λ on a routine web search but low-λ on
  a medical "your-money-or-your-life" query; a paid assistant spends more on a
  hard coding task than on a greeting. The model is "λ is a dial each operator
  sets per context," not "company X's λ = 0.3."
- **This is inferred from incentives, not disclosed.** No operator publishes its
  λ. We are reasoning about the *economic pressure* on it — volume and
  cost-of-error — which is defensible; the company names are **archetypes of a
  position on the spectrum**, not claims about any product's internal numbers.

## What you'd actually train (and how)

"Routing as RL" names the *objective*, not necessarily the algorithm. Matching the
model to the decision structure:

- **Single decision per query** (pick one backend/model, see reward, done) → this
  is a **contextual bandit**, not full RL: context = query features, arm =
  backend, reward = quality − λ·cost. LinUCB / Thompson sampling, usually trained
  offline. Most production model-routers are this.
- **Genuinely multi-step** (call, see result, decide to continue or **stop**) →
  a small **MDP**; Q-learning / DQN fits a discrete backend set.
- **Rich or LLM-driven action space** → policy-gradient (**PPO**, the RLHF
  algorithm) — flexible but sample-hungry and usually overkill for "pick 1 of 5."

**How companies actually train it — mostly offline, not live RL.** The common
pipeline: *log production traffic (query, route taken, outcome + cost) → define
reward = quality − λ·cost → train a classifier or offline bandit (or just tune
heuristic thresholds like λ and the escalate-to-big-model cutoff) on those logs →
validate offline → A/B test on a traffic slice → promote and periodically
retrain.* Online learning shows up mostly as controlled experimentation, not
gradient updates in production.

It skews offline for two structural reasons: the **reward is delayed and
estimated** (you rarely know answer quality at request time — clicks and
thumbs-up arrive later), and **online exploration is risky** (an online RL agent
must deliberately serve worse routes to learn, spending real money and degrading
real users' answers). So most teams explore on logs, and full online deep RL is
reserved for a few very-high-volume surfaces with the infra to explore safely.
(This is the typical industry pattern, not a claim about any named company's
internal pipeline.)

## A walk-through: Netflix-style search

To make the whole pipeline concrete, trace one query through a streaming-service
search. This is an **illustrative reconstruction** — the search-routing specifics
are the lesson's construction — but the core machinery is not invented: Netflix
has publicly framed its recommendation decisions as a **contextual bandit** (a
single-step RL problem) and written about reward design and the offline/
experimentation infrastructure behind it (see "Published in the wild" below).

**Setup.** A user types *"space movies with a female lead."* Search can route to a
cheap lexical/metadata lookup (title/genre), a vector index (semantic match on
plot and themes), a personalization service (rank by *this* user's taste), and
maybe an LLM reranker to interpret the phrasing. Costs differ sharply — lexical is
near-free; personalization and the LLM step burn real compute and latency.

**The RL terms, instantiated:**

- **quality** — not a request-time nDCG label but a *behavioral proxy*: did the
  user click, and did they **play and keep watching** rather than bounce back and
  reformulate? An estimated, delayed signal — exactly the "reward you don't have
  when you act" problem. (Netflix has written specifically about optimizing for
  *long-term* satisfaction, not just the immediate click.)
- **cost** — vector-search and ranking compute, the latency the user waits (a slow
  box loses people), and GPU time when the reranker fires — all multiplied across
  enormous query volume.
- **λ** — high-ish. A massive-QPS consumer surface where most queries are easy
  ("the office") and a slightly worse result on an easy query is tolerable. So:
  serve the cheap path to the easy majority, reserve the semantic+LLM path for
  genuinely ambiguous queries like "space movies with a female lead." The
  high-λ consumer archetype, made concrete.

**How it's trained — the offline loop applied.** Log each search (query, route
taken, outcome = play / watch-time / reformulation, plus cost) → define reward =
engagement − λ·(compute + latency) → train an offline router/bandit to predict the
best route per query → A/B test on a traffic slice against the incumbent → promote
if it wins and retrain as the catalog and tastes drift.

**The payoff.** The router learns from logs that "the office" should stop at the
cheap path (more spend wouldn't raise engagement) while "space movies with a
female lead" earns the semantic+LLM path (where the extra cost *does* buy enough
engagement to justify λ). That is reward = quality − λ·cost doing its job: not
maximizing quality, not minimizing cost, but spending only where it pays.

**Published in the wild** (these support the *method* — bandit framing, delayed
reward, offline + A/B training — not a specific λ-router, which is this lesson's
synthesis):

- Netflix — [recommendations as a contextual bandit and long-term-satisfaction
  reward](https://netflixtechblog.com/recommending-for-long-term-member-satisfaction-at-netflix-ac15cada49ef);
  [infra for contextual bandits and
  RL](https://netflixtechblog.com/ml-platform-meetup-infra-for-contextual-bandits-and-reinforcement-learning-4a90305948ef).
- Airbnb — [embedding-based retrieval validated by A/B on booking
  conversion](https://arxiv.org/html/2601.06873v1); [interleaving for faster
  ranking experiments](https://medium.com/airbnb-engineering/beyond-a-b-test-speeding-up-airbnb-search-ranking-experimentation-through-interleaving-7087afa09c8e).
- LinkedIn — [learned search ranking at scale, A/B'd](https://content.linkedin.com/content/dam/engineering/site-assets/pdfs/linkedin_search.pdf).

## Ties to

- Builds on: routing policy (Lesson 3.1).
- Feeds: cost-aware routing (Lesson 3.8).
