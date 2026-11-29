# Extra 4.E3 — Personalization & Context

**Tag:** [extra] · **Status:** optional, deepens core · **Day:** 4 appendix

## Summary

The core course answers every query the same way for everyone. Real answer
engines don't: the "best" answer depends on *who is asking* and *what they've
done before*. **Personalized retrieval** tailors ranking (and now synthesis) to a
user by folding in a user model alongside the query.

The classic move — and still the backbone — is to use **implicit signals** rather
than asking users to declare preferences: past clicks, dwell time, purchases, and
history build a profile that re-ranks results within a relevance-feedback
framework. (This is the same behavioral-signal idea as Era 2's booking-log
training, now applied at query time instead of training time.)

Two things make this a genuine topic rather than a tweak:

- **It interacts with the cross-cutting concerns.** Personalization needs user
  data, which raises privacy and permissions questions, and it can create filter
  bubbles — relevant to the eval story, because a globally-measured metric can
  hide per-user regressions.
- **In the LLM era it moves into the prompt.** A user profile becomes context the
  generator conditions on, so personalization and Era 4 synthesis merge: the same
  retrieved evidence can yield different answers for different users.

The teaching point: "query → answer" is really "(query, user, history) → answer."
The core course holds the last two constant to keep the story clean; a production
system rarely can.

## Why it extends the core

- Adds the per-user / per-session dimension to Lesson 4.1 (RAG pipeline): the
  answer is conditioned on a user model, not just the query.
- Reconnects to Era 2's behavioral-signal theme (implicit feedback) and to the
  cross-cutting privacy/eval concerns.

## Sources

- Teevan, Dumais & Horvitz, "Personalizing Search via Automated Analysis of
  Interests and Activities" (SIGIR 2005),
  [PDF](https://haystack.csail.mit.edu/papers/teevan.sigir05.pdf) — implicit
  interest signals for re-ranking.
- "Personalization in Text Information Retrieval: A Survey"
  ([OpenReview](https://openreview.net/pdf?id=0x1_PQZW9mK)).

*Content was rephrased for compliance with licensing restrictions. Verify
against the sources before teaching; this summary is from search-level reading.*
