# Lesson 1.6 — The Link Graph

**Tag:** [lecture] · **Block:** Concept 2 · **Day:** 1 — Lexical & Link-Graph Search

## Summary

Lexical scoring answers "does this document match the words?" but not "is this
document trustworthy?" The web's hyperlink structure offers a second signal:
treat each link as a vote. This lesson frames the web as a directed graph and
separates *relevance* (term overlap) from *authority* (who links to you),
motivating why a link-based score is needed alongside BM25 — and setting up
PageRank.

## Two different questions

Everything in Day 1 so far answers one question: *does this document contain the
query words?* BM25 answers it well. But consider a medical query where ten
thousand pages all match the words equally — a world-class hospital's page, a
student's class notes, and a content farm spinning keywords for ad revenue. On
the text alone, they can look indistinguishable.

Lexical scoring measures **relevance**: is this page *about* the query? It cannot
measure **authority**: is this page *trustworthy or important*? Authority is not
in the page's own words — any page can claim to be authoritative. It has to come
from somewhere outside the text. The web's hyperlink structure is that outside
signal.

## Links as votes

The founding insight of web search: **a hyperlink from page A to page B is a vote
by A for B.** People link to pages they find useful, so an inbound link is a small,
independent endorsement. Count the votes and a page's importance starts to emerge
from the collective behavior of everyone who links — information no single page
controls.

But raw vote-counting is naive, and the refinements are what make the idea work:

- **Votes are weighted by the voter's own importance.** A link from a major news
  outlet should count for more than a link from an unknown blog. Importance is
  therefore *recursive* — a page is important if important pages link to it —
  which is precisely the circular definition PageRank resolves (Lesson 1.7).
- **Votes are diluted by how freely they are given.** A page that links to a
  thousand others spreads its endorsement thin; each of its links carries less
  weight than a link from a page that points to only a few.

## The web as a directed graph

Model the web as a **directed graph**: each page is a node, each hyperlink a
directed edge from source to target. Two numbers per node matter:

- **In-degree** — how many pages link *to* it (votes received).
- **Out-degree** — how many pages it links *out* to (votes cast).

In-degree is a first, crude authority signal, and out-degree is what dilutes each
outgoing vote. But in-degree alone is easy to game — spin up a thousand junk
pages all linking to your target and its in-degree soars. The fix is the recursive
weighting above: those thousand junk pages have no authority themselves, so the
votes they cast are nearly worthless. Authority has to *flow in* from pages that
already have it, which is hard to fake at scale.

## Relevance and authority are complementary

The two signals fail in different ways, and that is the whole point of using both:

- **Relevance without authority** returns pages about the right topic that may be
  low-quality, spammy, or wrong.
- **Authority without relevance** returns important pages — a famous homepage —
  that have nothing to do with the query.

A real ranking combines them: BM25 (and later, neural retrieval) finds pages
*about* the query; a link-based authority score helps order those candidates by
*trustworthiness*. The next two lessons make authority precise — PageRank defines
it as a random surfer's stationary distribution (1.7), and power iteration
computes it (1.8).

## Ties to

- Complements: BM25 relevance scoring (Lesson 1.4).
- Feeds: PageRank (Lesson 1.7).
