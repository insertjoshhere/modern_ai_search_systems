# Lesson 5.8 — RL with Verifiable Rewards (RLVR)

**Tag:** [lecture] · **Block:** Concept 2 · **Day:** 5 — Search in Reasoning Space

## Summary

When correctness is automatically checkable — a math answer, a passing test — a
model can be trained with that checker as the reward signal, rather than with
human preference labels. This lesson introduces RL with Verifiable Rewards
(RLVR), why verifiability makes the reward trustworthy, and where it applies and
where it doesn't. It connects the day's verifier theme to how frontier reasoning
models are actually trained, and points to where the field is heading.

## From verifier-at-inference to verifier-as-reward

Everything so far used a verifier (Lesson 5.5) at *inference time* — to judge
branches during a search. RLVR asks a different question: what if the verifier
becomes the **training signal** itself? If correctness is automatically checkable,
you can train the model to reason better by rewarding it whenever its answer
passes the check — no human labels required.

That "no human labels" part is the leap. The dominant way to align models, RLHF
(RL from Human Feedback), trains against a reward model learned from human
preference judgments. RLVR replaces that learned, approximate reward with a
**verifiable** one:

| | Reward source | Trustworthy? |
|---|---|---|
| **RLHF** | A model trained on human preference labels | Approximate — can be gamed, reflects labeler bias |
| **RLVR** | An automatic check (test passes, math answer matches) | Exact — ground truth, hard to game |

## Why verifiability makes the reward trustworthy

The reason this matters is the reward-hacking problem. RL optimizes *whatever*
reward you give it, relentlessly — including the reward's flaws. A *learned* reward
model has blind spots, and a policy trained against it will discover and exploit
them, producing answers that score high without being good (the same failure a
fallible inference-time verifier has, Lesson 5.5, now baked into training).

A *verifiable* reward closes that gap. A unit test either passes or it does not; a
math answer either equals the known result or it does not. There is no blind spot
to exploit because the reward *is* the ground truth, not a proxy for it. The model
cannot fool the checker into calling a wrong answer right — so optimizing the
reward genuinely means getting better at the task. The loop:

```
model generates a reasoning attempt
      │
      ▼
automatic verifier checks the answer  →  reward = pass/fail
      │
      ▼
reinforce the reasoning that led to passes
```

Run at scale, this teaches the model to produce the kind of long, branching,
self-correcting reasoning that Day 5 has been building by hand — the behavior
behind frontier reasoning models is, in large part, learned this way.

## Where it applies — and where it doesn't

RLVR's power and its limit are the same fact: it needs a verifier, so it is
confined to **verifiable domains**.

- **Works:** math (checkable answers), code (runnable tests), formal logic and
  proofs, constrained puzzles — anywhere a cheap, exact checker exists.
- **Doesn't, directly:** open-ended writing, summarization, judgment, taste,
  strategy — tasks with no crisp automatic check, where you are back to learned
  (fallible) rewards or human feedback.

This is the same dividing line as Lesson 5.5: the presence of a good verifier
decides what is possible. Extending verifiable-style training to fuzzy domains —
via learned step-level checkers and other tricks — is an active research frontier,
and the optional [2026 extra content](./extra/README.md) (process reward models)
goes there.

## Closing the verifier thread

RLVR is the natural capstone of the day's logic. A verifier first *guided* a
search (5.5), then *triggered* backtracking (5.6), and now *trains the policy
itself* (5.8) — the same ground-truth signal applied at inference, then at
training. It is also where the course meets the present: the reasoning models
making headlines are search-over-reasoning plus verifiable-reward training, which
is to say, the ideas of this week assembled at scale. A fitting note to end on
before the arc is retold — classic search, reborn inside the model, and now taught
to the model by the very checks the search relied on.

## Ties to

- Generalizes: verifiers (Lesson 5.5) into a training signal.
- Context for: the week's closing discussion.
