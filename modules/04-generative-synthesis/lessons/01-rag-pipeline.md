# Lesson 4.1 — The RAG Pipeline

**Tag:** [lab] · **Block:** Concept 1 → Lab 1 · **Day:** 4 — Generative Synthesis & Grounded Answer Engines

## Summary

Retrieval-Augmented Generation (RAG) is the backbone of modern answer engines:
retrieve relevant evidence, augment the prompt with it, then let a model
generate an answer grounded in that evidence rather than from memory alone. This
lesson lays out the retrieve → augment → generate flow end to end and is the
core build of Lab 1, turning the retrieval and routing of earlier days into an
actual answer.

## Why RAG exists

A language model on its own answers from *memory* — the patterns baked into its
weights at training time. That memory has three problems for a search system: it
is **stale** (frozen at the training cutoff), it has **no sources** (you cannot
check where an answer came from), and it **confabulates** (when it does not know,
it often produces something plausible anyway). Days 1–3 built machinery that
fixes exactly those gaps — fresh, checkable *evidence* on demand. RAG is the
bridge that puts that evidence in front of the model so the answer comes from
retrieved documents, not from memory alone.

The reframing: don't ask the model "what do you know?" Ask it "here is what the
documents say — now answer the question using *this*."

## The three steps

```
query
  │
  ▼  ① RETRIEVE   find evidence (Days 2–3: hybrid retrieval, routing)
retrieved chunks
  │
  ▼  ② AUGMENT    build a prompt: question + retrieved context + instructions
augmented prompt
  │
  ▼  ③ GENERATE   LLM writes an answer grounded in the supplied context
answer
```

**① Retrieve.** Everything from the earlier days feeds this step. The query (or
its sub-queries, after routing) fetches the most relevant chunks — this is where
hybrid retrieval, re-ranking, and chunking all pay off. The quality ceiling of
the whole pipeline is set here: *the model can only ground in what retrieval
returns.*

**② Augment.** Assemble the model's prompt from three parts — the user's
question, the retrieved chunks as context, and an instruction that tells the
model to answer *from the context*. A typical shape:

```
Use ONLY the context below to answer. If the context does not
contain the answer, say you don't know. Cite the source of each claim.

Context:
[chunk 1] ...
[chunk 2] ...

Question: {user question}
```

That instruction is not decoration — it is what steers the model away from its
memory and toward the evidence, and it is the hook that grounding and citations
(Lesson 4.3) build on.

**③ Generate.** The model writes the answer conditioned on the context. Done
well, the answer is traceable to specific retrieved spans; done carelessly, the
model ignores the context and falls back on memory anyway — the failure modes the
afternoon dissects.

## The pipeline is only as strong as each stage

RAG inherits every upstream decision. Weak retrieval starves the generator of
evidence (Lesson 4.2 tries to fix this with query rewriting). Too much context
drowns the relevant passage (Lesson 4.6). And the structure is **single-pass** —
retrieve once, generate once — so a mistake at any stage flows straight to the
answer with no chance to correct it (Lesson 4.7). That last limitation is the
wall this whole module builds toward, and what Day 5 is designed to break.

For now the key move is the one in the name: generation *augmented by* retrieval.
Lab 1 builds this end to end — retrieve context, generate a grounded answer — and
adds the citations that make the answer checkable.

## Ties to

- Builds on: retrieval (Day 2) and routing (Day 3) to supply evidence.
- Lab: built hands-on in Lab 4.1.
