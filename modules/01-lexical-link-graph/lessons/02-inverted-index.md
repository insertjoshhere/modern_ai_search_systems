# Lesson 1.2 — The Inverted Index

**Tag:** [lab] · **Block:** Concept 1 → Lab 1 · **Day:** 1 — Lexical & Link-Graph Search

## Summary

The inverted index is the data structure that makes search over billions of
documents fast: instead of scanning every document, it maps each term to a
postings list of the documents that contain it. This lesson introduces the
term → postings model, how postings support fast Boolean (AND/OR) queries, and
why this inversion is what lets lexical search scale. It is the foundation the
rest of Day 1 builds ranking on top of.

## Ties to

- Builds on: text preprocessing (Lesson 1.1).
- Lab: built hands-on in Lab 1.1.
