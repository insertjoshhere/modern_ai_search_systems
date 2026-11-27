# Lesson 4.5 — Hallucinated Synthesis

**Tag:** [lecture] · **Block:** Concept 2 · **Day:** 4 — Generative Synthesis & Grounded Answer Engines

## Summary

When retrieval returns nothing useful, a generative model will often answer
anyway — fluently and wrongly. This lesson names that failure mode: synthesis
untethered from evidence, where grounding silently breaks because there was
nothing to ground to. Recognizing it is the first step toward the evaluation and
recovery strategies that follow, and it is a key reason single-pass RAG is not
the end of the story.

## Ties to

- Failure of: the RAG pipeline (Lesson 4.1) when retrieval is empty.
- Detected by: faithfulness evaluation (Lesson 4.9).
