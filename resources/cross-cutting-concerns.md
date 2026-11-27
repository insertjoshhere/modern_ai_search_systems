# Cross-cutting concerns

Four things that textbooks skip and every real job assumes. They aren't tied to
one era — they recur across the whole pipeline — so this is the one place they
live, and each era's materials drop a short **"In the workplace"** hint pointing
back here.

Why this matters for this course's audience: whether you're a new grad about to
join a modern team or a working professional retooling, these are the concerns a
reviewer or a production incident will raise on day one. Knowing the algorithms
isn't enough; you have to know how they behave under real constraints.

---

## 1. Permissions & access control (ACLs)

**What it is.** Who is allowed to see which documents, and how that restriction
is enforced during retrieval — not after. In most enterprises, two users running
the same query must get different results because they have different access.

**Why the workplace cares.** Leaking a document a user shouldn't see is a
security incident, not a relevance bug. "Retrieve, then filter out what they
can't see" is often wrong: it leaks counts, can blow result sets, and may expose
snippets in citations.

**Where it surfaces in the course.**
- **Era 1:** ACLs as a filter at the index/postings level.
- **Era 3:** routing only to sources the user is authorized to hit.
- **Era 4:** never cite or synthesize from a span the user can't access.

---

## 2. Freshness & incremental indexing

**What it is.** Keeping the index current as documents are added, changed, or
deleted — without rebuilding everything. How stale can results be, and how
cheaply can an update propagate?

**Why the workplace cares.** Real corpora change constantly (prices, tickets,
docs). Full re-indexing is too slow and expensive; the cost and latency of a
single update is a first-order design constraint.

**Where it surfaces in the course.**
- **Era 1:** updating an inverted index incrementally vs. rebuilding.
- **Era 2:** **already concrete** — Lab 2.2 measures per-update cost and shows
  it driving Airbnb's IVF-over-HNSW choice (frequent price/availability updates
  blew up the graph index). This is freshness as an architecture decision.

---

## 3. Eval datasets & regression gating

**What it is.** A held-out, versioned set of queries with known good answers,
run automatically so a change that *improves* one thing but *breaks* another is
caught before it ships. The gate: don't merge if a key metric regresses.

**Why the workplace cares.** Search/answer quality is easy to break invisibly.
Teams that move fast without a regression gate ship silent quality drops. "It
felt better" is not evidence; a scored eval set is.

**Where it surfaces in the course.**
- **Era 1:** the evaluation-metrics lesson (precision@k, recall, MRR, nDCG) is
  the vocabulary a gate is built on.
- **Era 2:** recall@k on a fixed set to prove hybrid beats either retriever.
- **Era 4:** faithfulness eval that catches an injected hallucination — a
  regression test in spirit.
- **Repo-wide:** the lab checkers (e.g. Lab 2.2's `run_lab.py`) are themselves a
  form of regression gate.

---

## 4. Observability & cost attribution

**What it is.** Being able to see what the system did on a given request — which
backends it hit, how long each took, how many tokens/dollars it spent — and
attribute that cost to a query, a feature, or a user.

**Why the workplace cares.** Modern retrieval+LLM pipelines have real per-query
cost and latency. Without attribution you can't find the expensive path, can't
set a budget, and can't explain the bill. "Why is this slow/expensive?" is a
question you will be asked.

**Where it surfaces in the course.**
- **Era 3:** **already concrete** — cost-aware routing (Lab 3.2) makes
  latency/compute a budgeted, measured quantity. Attribution is what makes a
  budget enforceable.
- **Era 5:** test-time compute spends tokens to think; bounding and attributing
  that spend is the whole point of adaptive compute.

---

## How this is taught

These are **hints, not a sixth day.** Each anchor era carries a one-paragraph
"In the workplace" callout linking here, so the concern is raised in context
without derailing the core lesson. An instructor can expand any of them into a
full discussion; a self-paced learner gets the pointer and the reason it matters.
