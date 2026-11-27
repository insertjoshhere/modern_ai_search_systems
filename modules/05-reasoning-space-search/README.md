# Era 5 — Search in Reasoning Space (Test-Time Compute)

> Tree/Graph-of-Thoughts, programmatic verifiers, backtracking, RL with
> Verifiable Rewards: treating thinking itself as a search problem.

**Teaching this?** See the [Day 5 lesson plan](./LESSON-PLAN.md) for a 9-to-5
timetable mapping these concepts onto two labs.

## Where this era sits in the arc

The arc closes by returning to its own beginning. Era 1 searched a document
index; Era 5 searches a space of **reasoning steps**. The model branches into
candidate thoughts, scores them, verifies promising ones, and backtracks from
dead ends — the classic symbolic-AI search (A*, minimax, MCTS) reborn inside a
neural model's inference. The intelligence now lives in the **search over the
model's own reasoning**.

## What it solved

- **Multi-step correctness:** branch and explore instead of committing to the
  first chain of thought.
- **Verification:** score intermediate hypotheses with a verifier (a program, a
  test, a checker) rather than trusting fluency.
- **Recovery:** backtrack from a bad path instead of propagating its error.

## Where it hit a wall

- **Latency and token cost:** exploring many branches is expensive; without an
  adaptive compute policy it is wasteful. Bounding the search (how much to
  think, when to stop) is the live research frontier.

> **Going to the edge?** The optional [2026 frontier extra content](./lessons/extra/README.md)
> extends this day to current research: the test-time scaling taxonomy, process
> reward models, adaptive compute allocation, and Deep Research agents.

## Key concepts

- Reasoning as state-space search; connecting A*, minimax, and **MCTS** to
  modern inference.
- **Chain / Tree / Graph of Thoughts** and how they differ.
- **Verifiers**: programmatic checks, unit tests, self-consistency, learned
  reward models.
- **Backtracking** and bounded search; adaptive **test-time compute**.
- **RL with Verifiable Rewards (RLVR)**: training a policy when correctness is
  checkable.

> **In the workplace.** Reasoning search spends tokens — sometimes a lot — to
> think, so **observability & cost attribution** is the difference between
> "adaptive compute" and a runaway bill. You need to see how much a request spent
> thinking and tie it back to the query, which is exactly what a bounded,
> attributed compute budget enforces. See
> [cross-cutting concerns](../../resources/cross-cutting-concerns.md).

## Labs

| Lab | Goal | Success criterion |
|-----|------|-------------------|
| 5.1 Tree-of-Thoughts | Branch, score, and expand thoughts | Solves tasks that single-pass reasoning fails |
| 5.2 Verifier + bounded backtrack | Add a programmatic verifier and backtracking under a search budget | Rejects wrong branches and recovers a correct answer while holding token cost to a cap |

Labs live in [`./labs/`](./labs).

## Readings

- TODO: Wei et al., "Chain-of-Thought Prompting."
- TODO: Yao et al., "Tree of Thoughts"; Besta et al., "Graph of Thoughts."
- TODO: RLVR / verifiable-reward references.

## Checkpoint

You can implement a bounded Tree-of-Thoughts with a verifier and explain the
latency/quality/cost trade-off it manages — and connect it back to Era 1's
original idea of searching an index.
