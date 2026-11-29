# Extra 2.E1 — How Embedding Models Are Actually Trained

**Tag:** [extra] · **Status:** optional, deepens core · **Day:** 2 appendix

## Summary

Core Lessons 2.9 (two-tower) and 2.10 (contrastive training) explain the
*objective* — pull a query toward relevant items, push it from irrelevant ones.
This lesson answers the practical questions a learner actually asks next: **where
does an embedding model come from, who trains it, and on what?** Three answers
matter in practice:

1. **Off-the-shelf vs. in-house.** Most teams start with a pre-trained
   general-purpose embedding model (open-weight or an API) and never train their
   own. You train (or fine-tune) in-house only when your domain vocabulary,
   relevance notion, or latency/cost constraints make a general model
   insufficient — and when you have the labeled or behavioral data to do it. The
   Airbnb case in the core module is exactly this: they had booking logs, so an
   in-house two-tower model paid off.

2. **The data is the hard part, not the architecture.** A fine-tune needs
   (query, positive, negative) triples. Teams mine positives and hard negatives
   from behavioral logs (clicks, bookings, purchases) rather than hand-labeling —
   the same "seen but not booked = hard negative" trick from Lesson 2.10. Where
   no logs exist, a stronger model can generate or label pairs.

3. **Distillation and sizing.** A slow, accurate **cross-encoder** teacher can
   train a fast **bi-encoder** student to imitate its relevance scores — you get
   much of the accuracy at serving-time speed. Separately, **Matryoshka**
   training nests coarse-to-fine information inside one vector so you can
   truncate it to a shorter dimension (cheaper storage/ANN) with graceful
   quality loss — the knob behind "shortened" embeddings in modern APIs.

## Why it extends the core

- Answers the natural follow-up to Lesson 2.9 (two-tower) and Lesson 2.10
  (contrastive training): the *provenance and economics* of an embedding model,
  not just its loss function.
- Connects to the course's cost/serving theme — distillation and Matryoshka
  truncation are both quality-vs-cost levers, echoing Day 3's budget framing.

## Sources

- Lin, Nogueira, Yang et al., "Distilling Dense Representations for Ranking using
  Tightly-Coupled Teachers" (TCT-ColBERT), arXiv
  [2010.11386](https://arxiv.org/abs/2010.11386) — cross-encoder/late-interaction
  teacher distilled into a dual-encoder student.
- Kusupati et al., "Matryoshka Representation Learning," arXiv
  [2205.13147](https://arxiv.org/abs/2205.13147) — nested embeddings truncatable
  to smaller dimensions at inference.

*Content was rephrased for compliance with licensing restrictions. Verify
against the sources before teaching; this summary is from search-level reading.*
