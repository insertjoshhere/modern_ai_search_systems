# Extra content — depth beyond the core day

**Optional.** These lessons sit past the core Day 2. The five-day arc is complete
without them; they exist so that when a learner asks a natural follow-up — *how
are embeddings actually trained? what about images? isn't there a re-ranking
step?* — there is a grounded answer to point to rather than a shrug.

They are **not** part of the 9:00–16:45 timetable. Use them as pre-reading, an
optional deep-dive, or the seed of a longer (semester-length) version of this
module.

## Lessons

1. [How embedding models are actually trained](./01-how-embeddings-are-trained.md) — off-the-shelf vs. in-house, data mining, distillation, Matryoshka sizing.
2. [ColBERT & multi-vector late interaction](./02-colbert-late-interaction.md) — the canonical answer to the single-vector bottleneck.
3. [The re-ranking stage](./03-reranking-stage.md) — cross-encoder and LLM (pointwise/listwise) re-rankers as a pipeline stage.
4. [Multimodal retrieval](./04-multimodal-retrieval.md) — CLIP-style text↔image retrieval; the same recipe, a different encoder.

## How this maps to the core lessons

| Extra lesson | Deepens / extends |
|--------------|-------------------|
| How embeddings are trained | Lesson 2.9 (two-tower), Lesson 2.10 (contrastive training) |
| ColBERT / late interaction | Era 2 wall (single-vector bottleneck); sits between Lessons 2.2 and 2.3 |
| Re-ranking stage | Lesson 2.3 (cross-encoders), Lesson 2.5 (RRF); bridge to Era 4 |
| Multimodal retrieval | Lesson 2.2 (bi-encoders), Lesson 2.10 (contrastive); sets up multimodal RAG in Era 4 |

## Caveats

- **Optional and non-canonical.** The core week does not depend on this folder;
  nothing here is required to pass Day 2's labs or checkpoint.
- **Verify before teaching.** Summaries are from search-level reading, not full
  papers. Re-read the linked sources and check any figures before presenting.
- **Content was rephrased** from the sources for compliance with licensing
  restrictions; each lesson links its primary source for attribution.
