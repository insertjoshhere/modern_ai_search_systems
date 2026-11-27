# Modern AI Search & Answer-Finding Systems
# Modern AI Search & Answer-Finding Systems

**A one-week, zero-to-hero bootcamp.** Five days, five eras: go from matching
keywords in an index to neural semantic retrieval, to RL-guided routing, to
test-time reasoning graphs that actively search for verified answers.

Most material splits this into disconnected silos (classical Information
Retrieval on one side, symbolic AI search on the other) or reduces it to "put
your docs in a vector database." This week tells one unified story: **how
machines move from a query to a trusted answer**, and how each generation of
that machinery hit a wall that the next one was built to climb. You build a
working piece of each era with your own hands.

---

## Who this is for

Developers and technical folks who want the full picture behind the "RAG" and
"AI search" systems they keep being asked to build — in a focused week rather
than a semester. Equally at home for a self-paced run or an instructor-led
cohort.

**Assumed background:** comfortable reading and writing Python; basic linear
algebra (vectors, dot products); basic probability. No prior Information
Retrieval or deep-learning experience required — each concept is introduced as
the story needs it.

**Time commitment:** roughly one full day per era (about 5 days). Each day is a
short concept read plus two hands-on labs.

**Built for the modern workplace.** Alongside the algorithms, the week threads
in the production realities a new hire or a retooling professional is expected
to know — access control, keeping an index fresh, guarding quality against
regressions, and attributing cost — as short in-context hints. See
[cross-cutting concerns](./resources/cross-cutting-concerns.md).

---

## The core narrative arc: the 5 eras of AI search

| Era | Core mechanism | What it solved | Where it hit a wall |
|-----|----------------|----------------|---------------------|
| **1. Lexical & Link-Graph Search** | Inverted indexes, BM25, PageRank | Fast retrieval across billions of documents using exact keyword overlap and hyperlink authority | Vocabulary mismatch ("car" vs. "automobile") and no semantic understanding of intent |
| **2. Neural & Hybrid Retrieval** | Dense embeddings, bi-encoders vs. cross-encoders, ANN indexes (HNSW), Reciprocal Rank Fusion | Understanding conceptual meaning and intent even when exact keywords don't match | Single-vector bottlenecks, weak multi-hop reasoning, misses rare exact identifiers without hybrid lexical fallback |
| **3. Learned Query Routing & Fan-Out** | RL-trained query decomposition, multi-index routers, Mixture-of-Experts / tool routing, speculative/diffusion fan-out | Dynamically deciding *where* to look (SQL vs. vector vs. web API) and decomposing complex questions into parallel sub-queries | Naive routing wastes latency and compute; static pipelines can't recover when a sub-query returns junk |
| **4. Generative Synthesis & Grounded Answer Engines** | RAG pipelines, citation attribution, query rewriting, agentic "Deep Research" loops | Synthesizing multi-source evidence into direct, cited answers instead of 10 blue links | Hallucinated synthesis when retrieval fails, context-window noise, single-pass error propagation |
| **5. Search in Reasoning Space (Test-Time Compute)** | Tree/Graph-of-Thoughts (ToT/GoT), programmatic verifiers, backtracking, RL with Verifiable Rewards (RLVR) | Treating thinking itself as a search problem: branching, scoring intermediate hypotheses, backtracking before answering | High inference latency and token cost unless bounded by adaptive compute policies |

The through-line: every era keeps the same job (query → answer) but moves the
*intelligence* to a new place — first into the index, then into the embedding,
then into the router, then into the synthesizer, and finally into the reasoning
process itself.

---

## The week at a glance

Each day is one self-contained module following the same layout (overview,
concepts, labs, readings). Do them in order — each day is motivated by the wall
the day before hit.

| Day | Era | You'll build |
|-----|-----|--------------|
| **1** | [Lexical & Link-Graph Search](./modules/01-lexical-link-graph/README.md) | An inverted index + BM25 ranker, and PageRank from scratch |
| **2** | [Neural & Hybrid Retrieval](./modules/02-neural-hybrid-retrieval/README.md) | A hybrid dense + BM25 retriever, and Airbnb's real IVF-vs-HNSW serving trade-off |
| **3** | [Learned Query Routing & Fan-Out](./modules/03-query-routing-fanout/README.md) | A router that decomposes questions and fans out under a cost budget |
| **4** | [Generative Synthesis & Grounded Answer Engines](./modules/04-generative-synthesis/README.md) | A cited RAG answer engine and a faithfulness check |
| **5** | [Search in Reasoning Space (Test-Time Compute)](./modules/05-reasoning-space-search/README.md) | A Tree-of-Thoughts search with a verifier and bounded backtracking |

Supporting material:

- [Week plan](./SYLLABUS.md) — the day-by-day schedule and pacing.
- [Shared resources](./resources/README.md) — datasets, glossary, reusable utilities.
- [Cross-cutting concerns](./resources/cross-cutting-concerns.md) — the production realities (permissions/ACLs, freshness, eval & regression gating, observability/cost) that every era touches.
- [Lab template](./labs/TEMPLATE.md) — the format every hands-on lab follows.

---

## By the end of the week

You can:

1. Explain the mechanism, strengths, and failure mode of each of the five eras,
   and name the wall that motivated the next.
2. Implement a working BM25 index and a PageRank computation from scratch.
3. Build a hybrid retriever that fuses dense and lexical results, and explain
   when each contributes.
4. Design a query router that decomposes a complex question and dispatches
   sub-queries to the right backend.
5. Build a grounded, cited answer engine and measure its faithfulness to
   sources.
6. Implement a bounded test-time search (e.g. Tree-of-Thoughts with a verifier)
   and reason about its latency/quality/cost trade-offs.

---

## How to use this repository

- Each morning, read that day's module `README.md`; it frames the problem and
  the history in a few minutes.
- Spend the rest of the day on the two labs in `modules/<era>/labs/`; each
  starts from a skeleton and has a clear, checkable success criterion.
- Reach for [`resources/`](./resources/README.md) for shared datasets and the
  glossary when a term is unfamiliar.

Start with [environment setup](./resources/setup.md) to get a working Python
environment before Day 1.

---

## Status

This repository is an early skeleton. Each day's content and labs are stubbed
with clear outlines and TODOs so the week can be filled in incrementally. See
[`CONTRIBUTING.md`](./CONTRIBUTING.md) for how material is authored and the
conventions each day/module follows.

## License

See [`LICENSE`](./LICENSE) (placeholder — choose a license before publishing).
