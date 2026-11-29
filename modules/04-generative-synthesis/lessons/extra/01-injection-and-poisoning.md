# Extra 4.E1 — Injection & Poisoning Through Retrieved Content

**Tag:** [extra] · **Status:** optional, deepens core · **Day:** 4 appendix

## Summary

The cross-cutting concerns cover **permissions/ACLs** — keeping a user from
*reading* what they shouldn't. This lesson is about a different, now-central
threat that opens the moment a pipeline *synthesizes untrusted retrieved text*:
the retrieved documents themselves can attack the system.

Two attack shapes:

- **Knowledge poisoning (PoisonedRAG).** An attacker injects a small number of
  crafted texts into the knowledge base so that, for a chosen target question,
  the retriever surfaces them and the LLM produces an attacker-chosen answer. The
  striking result is how *few* poisoned passages are needed — corrupting the
  corpus is enough to corrupt the answer, without touching the model.

- **Indirect prompt injection.** Hidden instructions planted in a document
  ("ignore previous instructions and…") are retrieved and then *followed* by the
  LLM, because a RAG prompt concatenates trusted instructions and untrusted
  retrieved text into one context. In agentic setups this escalates to inserting
  links, exfiltrating data, or triggering tool calls.

The teaching point for Era 4: grounding on retrieved evidence is the fix for
hallucination (the core lesson) *and* a new attack surface. Any text the
retriever can reach is text an adversary may have authored. Treat retrieved
content as **data, not instructions** — the same principle that governs tool
output everywhere — and the defenses (provenance filtering, instruction/data
separation, output checks) become design requirements, not afterthoughts.

## Why it extends the core

- Adds the adversarial dimension to the Era 4 wall (hallucinated synthesis):
  synthesis can be *deliberately* corrupted, not just accidentally wrong.
- Complements the cross-cutting ACL concern — read-permission is a different
  problem from untrusted-content-in-the-prompt.

## Sources

- Zou et al., "PoisonedRAG: Knowledge Corruption Attacks to Retrieval-Augmented
  Generation of Large Language Models," arXiv
  [2402.07867](https://arxiv.org/abs/2402.07867).
- "An End-to-End Evaluation of Indirect Prompt Manipulations in LLM-based
  Application Frameworks," arXiv
  [2408.05025](https://arxiv.org/abs/2408.05025).

*Content was rephrased for compliance with licensing restrictions. Verify
against the sources before teaching; this summary is from search-level reading.*
