# Lesson 2.8 — Case Study: Airbnb Embedding-Based Retrieval

**Tag:** [lecture] · **Block:** Concept 2 · **Day:** 2 — Neural & Hybrid Retrieval

## Summary

This lesson frames the afternoon around a real production system: Airbnb's first
Embedding-Based Retrieval (EBR) for search. It sets up the problem — narrowing
millions of listings into a candidate pool a heavier ranker can score — and
previews the three decisions the rest of the day unpacks: how training data was
built, the two-tower architecture, and the ANN serving choice. It turns the
morning's theory into stakes learners can reason about.

## The problem Airbnb faced

A search over Airbnb's listings has to narrow *millions* of candidates down to a
page of results. The heavy ranking model that decides final order — scoring guest
preferences, price, quality, dozens of signals — is far too expensive to run over
every listing. So search needs a cheap first stage that reduces millions of
listings to a few thousand *candidates* the heavy ranker can afford to score.

That first stage is **Embedding-Based Retrieval (EBR)**: embed the query and
every listing, and retrieve the listings whose vectors are nearest the query.
This is the morning's theory — embeddings (2.1), bi-encoders (2.2), ANN search
(2.4) — deployed under real production load. The case study is how those ideas
survive contact with scale, constant change, and operational constraints.

## Three decisions the afternoon unpacks

The rest of the day follows the three decisions Airbnb had to make, each a
lesson:

1. **How do you train the embeddings?** The model has to learn what makes a
   listing relevant to a query. Airbnb built training pairs from real user trips
   rather than hand labels — **contrastive training with hard negatives**
   (Lesson 2.10).
2. **How do you architect the model for serving?** Encoding a listing per query
   is too slow, so the design splits into a **two-tower** model: a listing tower
   run offline, a query tower run live (Lesson 2.9) — the bi-encoder idea turned
   into a serving strategy.
3. **How do you index the vectors for retrieval?** The surprising one. A graph
   index (HNSW) scored better on recall, yet Airbnb shipped an inverted-file
   (IVF) index — because **updates, filters, and cluster balance** matter more
   than raw recall in production (Lesson 2.11, reproduced in Lab 2.2).

## Why this case earns a half-day

The headline lesson is in decision 3: **the best offline metric pointed at the
wrong production choice.** HNSW won on recall, the one number you would check
first, and was still the wrong index once you accounted for how often listings
change and how many queries carry a geographic filter. Keep that tension in mind
through the next three lessons — it is the bridge from "retrieval that scores
well" to "retrieval that ships," and it sets up Day 3's question of routing a
query to the right source in the first place.

## Ties to

- Grounds: two-tower (Lesson 2.9), contrastive training (Lesson 2.10), ANN-under-constraints (Lesson 2.11).
- Lab: motivates Lab 2.2.
