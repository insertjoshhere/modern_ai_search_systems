# Lesson 5.1 — Reasoning as State-Space Search

**Tag:** [lecture] · **Block:** Concept 1 · **Day:** 5 — Search in Reasoning Space

## Summary

The whole week comes full circle here: the classic search algorithms of symbolic
AI — A*, minimax, MCTS — reappear, but now the "states" are reasoning steps
rather than board positions or index entries. This lesson frames thinking itself
as search over a space of partial solutions, which is the mental model that
makes Tree-of-Thoughts, verifiers, and backtracking feel inevitable rather than
exotic. It explicitly connects Day 5 back to Day 1's idea of searching an index.

## The idea that closes the loop

Day 4 ended on a wall: a single forward pass has no way to catch its own mistakes
(Lesson 4.7). The fix is not a better model — it is a different *shape*. Instead of
generating one answer straight through, treat the model's own reasoning as a
**search problem**: explore many partial lines of thought, evaluate them, keep the
promising ones, abandon the rest.

The striking part is that this is not a new idea. It is the oldest idea in AI —
symbolic search over a state space — reappearing with the "states" redefined. The
whole week comes full circle here.

## The state-space vocabulary

Classic search describes any problem with four pieces. Reasoning fits all four:

| Search concept | Chess / puzzle | Reasoning search |
|----------------|----------------|------------------|
| **State** | A board position | A partial line of reasoning so far |
| **Action** | A legal move | The next reasoning step / thought |
| **Goal test** | Checkmate? | Is this a correct, complete answer? |
| **Heuristic** | Board evaluation | How promising is this partial reasoning? (Lesson 5.3) |

Once you see a reasoning trace as a *path through states*, the classic algorithms
transfer directly, and each maps to a Day-5 technique:

- **A\*** — expand the most promising frontier node first, ranked by a heuristic.
  This is Tree-of-Thoughts guided by a scorer (Lessons 5.2–5.3).
- **Minimax** — reason about an adversary's best response; relevant wherever a
  step must survive a counter (a verifier playing the adversary, Lesson 5.5).
- **MCTS (Monte Carlo Tree Search)** — sample rollouts, average their outcomes,
  and expand toward what wins. Self-consistency (Lesson 5.4) is a one-level
  special case: sample several complete rollouts and vote.

The point is not to implement A\* over text. It is that **branching, scoring,
backtracking, and bounding** — the moving parts of every classic search — are
exactly the moving parts of the rest of the day. Seeing the mapping makes
Tree-of-Thoughts, verifiers, and backtracking feel inevitable rather than exotic.

## The arc returns to Day 1

Day 1 searched an *index*: a fixed structure of documents, looking for the ones
that match. Day 5 searches a *reasoning space*: a structure the model generates on
the fly, looking for a path that solves the problem. The object changed — static
documents became dynamic thoughts — but the verb did not. It is still search:
enumerate candidates, score them, pursue the best, discard the rest.

That is the thesis the whole course has been building toward. Every era moved the
intelligence to a different place — into term statistics (Day 1), embeddings
(Day 2), the router (Day 3), the generator (Day 4), and finally into *search over
the model's own thinking* (Day 5). The last move is the first move again, one
level up. Hold that framing; every remaining lesson is one classic search
component, reborn inside the model.

## Ties to

- Closes the arc with: Day 1 (searching an index).
- Feeds: chain/tree/graph of thoughts (Lesson 5.2).
