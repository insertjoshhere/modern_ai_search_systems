# Extra 3.E1 — Knowledge Graphs & GraphRAG

**Tag:** [extra] · **Status:** optional, deepens core · **Day:** 3 appendix

## Summary

Core Lesson 3.2 (source selection) routes a sub-query to SQL, a vector store, or
a web/tool backend. It treats each backend as a flat lookup. But a major real
source type is neither flat table nor vector index: a **knowledge graph** of
entities and the relations between them. Retrieving over that structure is its
own technique, and the core day doesn't cover it.

**GraphRAG** builds a graph from the corpus — extract entities and relationships
with an LLM, then cluster them into a hierarchy of communities and summarize each
community. At query time it answers *global* questions ("what are the main themes
across this whole corpus?") by aggregating community summaries, and *local*
questions by walking the neighborhood around the relevant entities. This handles
a question type that plain top-k vector retrieval does badly: ones whose answer
is spread across many documents and requires connecting entities, not finding one
passage.

The teaching point for Era 3: *where* you route is not just "which store" but
"which **structure**." A graph backend supports multi-hop, entity-centric
questions — exactly the kind of query the core module's decomposition lesson
splits up — and it feeds richer, connected evidence into the Era 4 synthesizer.

## Why it extends the core

- Adds a structured/graph backend to Lesson 3.2's (source selection) menu of
  SQL / vector / web.
- The multi-hop, entity-linking questions GraphRAG targets are the same ones
  Lesson 3.3 (decomposition) breaks apart — a complementary approach.
- Bridges to Era 4: graph-structured evidence is what the synthesizer grounds on.

## Sources

- Edge et al. (Microsoft Research), "From Local to Global: A Graph RAG Approach to
  Query-Focused Summarization," arXiv
  [2404.16130](https://arxiv.org/abs/2404.16130).
- Han et al., "Retrieval-Augmented Generation with Graphs (GraphRAG)" (survey),
  arXiv [2501.00309](https://arxiv.org/abs/2501.00309).

*Content was rephrased for compliance with licensing restrictions. Verify
against the sources before teaching; this summary is from search-level reading.*
