# Extra 2.E4 — Multimodal Retrieval (Text ↔ Image and Beyond)

**Tag:** [extra] · **Status:** optional, frontier-adjacent · **Day:** 2 appendix

## Summary

The core module retrieves text with text. But the *same* bi-encoder +
contrastive recipe from Lessons 2.2 and 2.10 extends to other modalities, and
that is one of the biggest real-world gaps a text-only course leaves. **CLIP**
trains an image encoder and a text encoder jointly so that an image and its
caption land near each other in a shared space — trained by contrastive learning
on hundreds of millions of (image, text) pairs from the web, predicting which
caption goes with which image. The payoff: you can retrieve images with a text
query (and vice versa) with no per-class labels, because meaning is shared
geometry across modalities.

The structural insight for this course: **nothing in the two-tower + contrastive
design is specific to text.** Swap one tower's encoder for an image (or audio, or
video) encoder, keep the contrastive objective, and you have cross-modal
retrieval. "Multimodal RAG" then feeds retrieved images or figures into a
vision-language generator in Era 4 — the retrieval half is the direct descendant
of what this module already taught.

## Why it extends the core

- Generalizes Lesson 2.2 (bi-encoders) and Lesson 2.10 (contrastive training) to
  non-text modalities — the architecture is unchanged, only an encoder swaps.
- Sets up multimodal RAG as an Era 4 extension (retrieve figures/images, then
  synthesize with a vision-language model).

## Sources

- Radford et al., "Learning Transferable Visual Models From Natural Language
  Supervision" (CLIP, ICML 2021), arXiv
  [2103.00020](https://arxiv.org/abs/2103.00020).

*Content was rephrased for compliance with licensing restrictions. Verify
against the sources before teaching; this summary is from search-level reading.*
