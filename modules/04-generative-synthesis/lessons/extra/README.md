# Extra content — depth beyond the core day

**Optional.** These lessons sit past the core Day 4. The five-day arc is complete
without them; they exist so that natural follow-ups — *can retrieved text attack
the model? how do I actually score a RAG system? what about per-user answers?* —
have a grounded answer to point to.

They are **not** part of the 9:00–16:45 timetable. Use them as pre-reading, an
optional deep-dive, or the seed of a longer (semester-length) version of this
module.

## Lessons

1. [Injection & poisoning through retrieved content](./01-injection-and-poisoning.md) — the adversarial surface a RAG pipeline opens, distinct from access control.
2. [RAG evaluation depth](./02-rag-evaluation-depth.md) — reference-free metrics (RAGAS), LLM-as-judge reliability, building a gold set.
3. [Personalization & context](./03-personalization-and-context.md) — tailoring answers to a user, and the state the core course assumes away.

## How this maps to the core lessons

| Extra lesson | Deepens / extends |
|--------------|-------------------|
| Injection & poisoning | Era 4 wall (hallucinated/poisoned synthesis); distinct from ACLs in cross-cutting concerns |
| RAG evaluation depth | Lesson 4.9 (faithfulness eval) — the full metric suite and its reliability |
| Personalization & context | Lesson 4.1 (RAG pipeline) — adds the per-user/session dimension |

## Caveats

- **Optional and non-canonical.** The core week does not depend on this folder;
  nothing here is required to pass Day 4's labs or checkpoint.
- **Verify before teaching.** Summaries are from search-level reading, not full
  papers. Re-read the linked sources and check any figures before presenting.
- **Content was rephrased** from the sources for compliance with licensing
  restrictions; each lesson links its primary source for attribution.
