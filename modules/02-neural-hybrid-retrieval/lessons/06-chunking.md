# Lesson 2.6 — Chunking Strategies

**Tag:** [demo] · **Block:** Concept 1 · **Day:** 2 — Neural & Hybrid Retrieval

## Summary

A single embedding per long document blurs everything it contains, so documents
are split into chunks before embedding. Chunk size and overlap quietly decide
what can be retrieved: too large and the signal is diluted, too small and
context is lost. This lesson demos the same query over two different chunkings so
learners can see retrieval results shift, making the case that chunking is a
real design decision rather than a preprocessing afterthought.

## Why one vector per document fails

An embedding is a *fixed-size* summary (Lesson 2.1). Ask it to represent a
40-page manual in one vector and it must average everything into a single blurry
point — the vector ends up near the document's overall topic but close to none of
its specific passages. A query about one precise detail on page 30 finds nothing
sharp to match.

The fix is to **split documents into chunks** and embed each chunk separately.
Now a query matches the specific passage that answers it, not a blur of the whole
document. Chunking is the bridge between "embed text" and "embed text people can
actually search," and the two parameters that define it — size and overlap —
quietly set the ceiling on retrieval quality.

## Chunk size: the central trade-off

- **Too large** → the same blurring, scaled down. A 2,000-word chunk mixes many
  subtopics into one vector, diluting the signal for any single one. Retrieval
  gets vague.
- **Too small** → the opposite failure. A one-sentence chunk may lose the context
  that makes it meaningful. "It raised the limit to 50." *What* raised *which*
  limit? A chunk that strands a pronoun from its antecedent can match a query yet
  be useless once retrieved.

The sweet spot is usually a few sentences to a paragraph — large enough to stand
on its own, small enough to be about one thing. The right value depends on the
content: dense technical text chunks smaller than flowing narrative.

## Overlap: stitching the seams

A hard split can slice a sentence or idea in half, so the answer to a query ends
up straddling two chunks with neither containing it whole. **Overlap** repeats a
small tail of each chunk at the start of the next:

```
Chunk A: ... the reset procedure requires holding the button
Chunk B: holding the button for ten seconds until the light blinks ...
```

The shared phrase means a query about the full procedure matches at least one
chunk completely. Overlap costs some redundancy (more chunks, more storage, the
same text embedded twice) in exchange for not losing answers at boundaries. A
common starting point is 10–20% overlap.

## Seeing it shift — the demo

Run the same query over two chunkings of one document:

- **Large chunks, no overlap:** the query matches a big chunk whose vector is
  dominated by unrelated neighboring text; the relevant sentence is there but
  down-weighted, so the chunk ranks poorly or returns too much noise.
- **Paragraph chunks with overlap:** the query matches a tight chunk that is
  mostly the relevant passage; it ranks at the top and returns a clean, usable
  span.

Same document, same embedding model, same query — only the chunking changed, and
the results reorder. That is the whole lesson: chunking is a retrieval design
decision, not a preprocessing afterthought.

## Downstream stakes

Chunking choices made here propagate. In Day 4's RAG pipeline, retrieved chunks
become the *context* fed to a language model: chunks too large blow the context
budget and bury the answer, chunks too small omit the context the model needs to
reason. Getting chunking right is upstream of both retrieval quality and
generation quality.

## Ties to

- Feeds: dense retrieval quality (Lesson 2.2) and Day 4 RAG context.
