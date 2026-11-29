# Lesson 2.10 — Contrastive Training & Hard Negatives

**Tag:** [lecture] · **Block:** Concept 2 · **Day:** 2 — Neural & Hybrid Retrieval

## Summary

The two towers are trained with contrastive learning: pull a query and a
relevant (positive) item together in vector space, push irrelevant (negative)
items apart. This lesson explains how Airbnb built (positive, negative) pairs
from user trips — the booked listing as positive, seen-but-not-booked listings
as negatives — and why *hard* negatives matter: random negatives make the task
too easy and the embedding space learns little. It's a concrete lesson in how
training-data design, not just architecture, determines retrieval quality.

## How the towers learn

The two-tower model (Lesson 2.9) is only useful if a query vector actually lands
near the listings that answer it. Nothing about the architecture guarantees that
— it has to be *learned*. **Contrastive learning** is the training objective that
shapes the space:

- Pull a query and a **positive** (a relevant item) *together* in vector space.
- Push the query and **negatives** (irrelevant items) *apart*.

Repeated over millions of examples, this carves out a geometry where "near"
means "relevant" — exactly the property retrieval relies on. The model is never
told the absolute position of anything; it only ever learns *relative*
distances, which is why the choice of what to contrast against matters so much.

## Where Airbnb got its pairs

The elegant part of the case study is that Airbnb did not hand-label relevance.
It mined pairs from **real user trips**:

- **Positive:** the listing the user actually *booked* for a search — a strong,
  behavioral signal of relevance, far cheaper and more honest than a human
  guessing.
- **Negatives:** listings the user *saw but did not book* in that same search
  session.

Using real behavior as the training signal means the model learns what made
users choose one listing over others they were actively comparing — not an
annotator's notion of relevance.

## Why hard negatives matter

Here is the crux, and the lesson worth carrying beyond Airbnb. The *choice* of
negatives decides how much the model learns:

- **Random negatives** — a listing picked at random from the whole corpus — are
  almost always *obviously* irrelevant. A beach villa in Bali is trivially not
  the answer to a search for a ski cabin in Aspen. The model separates them with
  almost no effort, the loss drops fast, and it learns almost nothing useful. The
  task was too easy.
- **Hard negatives** — listings that are *plausible but wrong*, like the
  seen-but-not-booked ones in the same session — force the model to learn the
  fine distinctions that actually decide a booking: the difference between two
  Aspen cabins at similar prices where one got booked and one did not. That is
  where the signal is.

The principle: **a model learns from the difficulty of the negatives, not the
number of positives.** Easy negatives waste the gradient; hard negatives spend it
on the decisions that matter. "Seen but not booked" is a clever source of hard
negatives because the user already judged those listings relevant enough to view
and *still* passed — a near-miss, labeled for free by behavior.

## The takeaway

This lesson is as much about *data design* as about training. The same
architecture, trained on random negatives, produces a mediocre embedding space;
trained on hard negatives, a sharp one. Retrieval quality is decided as much by
what you contrast against as by the model you contrast with — a theme that
returns wherever learned retrieval appears later in the course.

## Ties to

- Trains: the two-tower model (Lesson 2.9).
