# Glossary

One-line definitions, grouped by era. Expand as modules are written.

## Era 1 — Lexical & Link-Graph Search

- **Inverted index** — a map from each term to the list of documents containing it.
- **TF-IDF** — term weighting that rewards frequent-in-doc, rare-in-corpus terms.
- **BM25** — a ranking function with term-frequency saturation and length normalization.
- **PageRank** — authority score from the stationary distribution of a random surfer on the link graph.

## Era 2 — Neural & Hybrid Retrieval

- **Embedding** — a vector representation where closeness approximates meaning.
- **Bi-encoder** — encodes query and document separately; fast, used for first-stage retrieval.
- **Cross-encoder** — encodes query and document jointly; accurate, used for re-ranking.
- **HNSW** — a graph-based approximate nearest-neighbor index.
- **Reciprocal Rank Fusion (RRF)** — combines multiple rankings by summing reciprocal ranks.

## Era 3 — Learned Query Routing & Fan-Out

- **Router** — a policy that decides which backend handles a (sub-)query.
- **Decomposition** — splitting a complex question into answerable sub-questions.
- **Fan-out** — running sub-queries in parallel and recombining results.
- **Mixture-of-Experts** — routing inputs to a subset of specialized sub-models.

## Era 4 — Generative Synthesis & Grounded Answer Engines

- **RAG** — retrieval-augmented generation: retrieve evidence, then generate an answer from it.
- **Grounding** — tying generated claims to retrieved source spans.
- **Faithfulness** — the degree to which an answer is actually supported by its sources.
- **Deep Research loop** — an agentic cycle of plan, retrieve, critique, iterate.

## Era 5 — Search in Reasoning Space

- **Chain / Tree / Graph of Thoughts** — linear vs. branching vs. networked reasoning structures.
- **Verifier** — a check (program, test, model) that scores a candidate reasoning step or answer.
- **Backtracking** — abandoning a reasoning path and resuming from an earlier state.
- **RLVR** — reinforcement learning with verifiable rewards, for tasks where correctness is checkable.
- **Test-time compute** — spending extra inference effort (search) to raise answer quality.
