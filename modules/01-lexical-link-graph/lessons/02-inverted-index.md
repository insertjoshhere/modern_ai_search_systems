# Lesson 1.2 — The Inverted Index

**Tag:** [lab] · **Block:** Concept 1 → Lab 1 · **Day:** 1 — Lexical & Link-Graph Search

## Summary

The inverted index is the data structure that makes search over billions of
documents fast: instead of scanning every document, it maps each term to a
postings list of the documents that contain it. This lesson introduces the
term → postings model, how postings support fast Boolean (AND/OR) queries, and
why this inversion is what lets lexical search scale. It is the foundation the
rest of Day 1 builds ranking on top of.

## The problem it solves

Suppose you have a million documents and a query for `cat`. The naive approach
scans every document looking for the word — a million reads for one query. That
does not scale, and most of the work is wasted on documents that never mention
the term.

The inverted index flips the problem around. Instead of asking "what words does
this document contain?" (a *forward* index), it precomputes the answer to "which
documents contain this word?" The word "inverted" is literally that reversal:
from document → terms to **term → documents**.

## Structure: terms and postings lists

An inverted index has two parts:

- A **dictionary** of every distinct term in the corpus.
- For each term, a **postings list** — the documents that contain it, usually
  sorted by document ID.

Take three preprocessed documents:

```
D1: cat sat mat
D2: dog sat log
D3: cat cat tree
```

The inverted index is:

```
cat  → [D1, D3]
dog  → [D2]
log  → [D2]
mat  → [D1]
sat  → [D1, D2]
tree → [D3]
```

Now the query `cat` is answered by one lookup: jump to `cat`, return `[D1, D3]`.
No scan of `D2` at all. The cost of a query depends on how many documents contain
the *query* terms, not on the size of the whole collection — which is exactly the
property that lets lexical search scale to billions of documents.

Real postings lists store more than document IDs. Adding the term's *frequency*
per document supports the ranking of Lessons 1.3–1.4; adding its *positions*
supports phrase queries ("New York" as adjacent words, not just both present).

## Boolean queries over postings

Because postings lists are sorted, Boolean operators become fast set operations:

- **AND** (`cat AND sat`) — intersect the two lists. Walk both in sorted order
  and keep IDs present in both: `[D1, D3] ∩ [D1, D2] = [D1]`.
- **OR** (`cat OR dog`) — merge the lists: `[D1, D3] ∪ [D2] = [D1, D2, D3]`.
- **NOT** (`sat AND NOT cat`) — walk `sat`'s list and drop anything in `cat`'s:
  `[D1, D2] − [D1, D3] = [D2]`.

The intersection is the workhorse, and sorting is what makes it cheap. Two sorted
lists of lengths `m` and `n` intersect in about `m + n` steps with a merge-style
walk — you never compare every pair. A good optimization is to **start with the
rarest term**: intersecting the shortest list first keeps the running result
small.

## From Boolean to ranked

Boolean retrieval answers "which documents match?" but not "which match *best*?"
A query for `cat sat mat` against a thousand matching documents returns a
thousand undifferentiated hits. The postings list — especially once it carries
per-document term frequencies — is the raw material the next lessons turn into a
*ranking*: TF-IDF and BM25 score each posting so the best documents rise to the
top.

## Ties to

- Builds on: text preprocessing (Lesson 1.1).
- Lab: built hands-on in Lab 1.1.
