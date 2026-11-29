# Lesson 1.1 — Text Preprocessing

**Tag:** [demo] · **Block:** Concept 1 · **Day:** 1 — Lexical & Link-Graph Search

## Summary

Before any ranking can happen, raw text has to be turned into comparable units.
This lesson walks through the preprocessing pipeline every lexical search system
shares: tokenization (splitting text into terms), normalization (lowercasing,
Unicode and punctuation handling), stop-word removal, and stemming or
lemmatization. We run a tokenizer over a sample sentence and watch what each
step adds or discards, so learners see how preprocessing choices quietly decide
what the index can ever match later.

## Why preprocessing exists

A search engine never compares raw strings. "The Cat's" and "cats" should match
the same concept, but as characters they share almost nothing. Preprocessing is
the pipeline that turns messy human text into a small set of normalized *terms*
the index can compare exactly. Every decision here is a trade-off: each step that
makes more things match also risks matching things that shouldn't.

A useful rule to state up front: **the query and the documents must go through
the exact same pipeline.** If documents are lowercased but the query is not,
"Cat" will never find "cat." Mismatched preprocessing is one of the most common
silent bugs in a search system.

## The pipeline, step by step

Take the raw sentence:

```
"The cats are RUNNING quickly—don't they?"
```

**1. Tokenization — split text into terms.** The first job is deciding where one
term ends and the next begins. Splitting on whitespace and punctuation gives:

```
["The", "cats", "are", "RUNNING", "quickly", "don't", "they"]
```

Already there are judgment calls: is `don't` one token or two (`do` + `n't`)? Is
a hyphenated word one token or two? Tokenization rules are language-specific —
languages without spaces between words (Chinese, Japanese) need a very different
approach.

**2. Normalization — collapse surface differences.** Fold case and strip accents
and stray punctuation so trivial variations map together:

```
["the", "cats", "are", "running", "quickly", "dont", "they"]
```

Lowercasing makes `RUNNING` and `running` match. This is almost always helpful,
with occasional costs — `US` (the country) and `us` (the pronoun) collapse into
one.

**3. Stop-word removal — drop words that carry little signal.** Function words
like *the, are, they* appear in nearly every document, so they do almost nothing
to distinguish one document from another. Removing them shrinks the index and
speeds up queries:

```
["cats", "running", "quickly"]
```

Modern ranking functions (Lesson 1.4) down-weight common words automatically, so
aggressive stop-word removal is less necessary than it once was — and it can
hurt, as in the phrase query "to be or not to be," which is *entirely*
stop words.

**4. Stemming or lemmatization — reduce words to a common root.** We want
*running*, *runs*, and *ran* to match *run*. Two approaches:

- **Stemming** chops affixes with crude rules — fast, approximate. A common
  stemmer turns *running → run*, *quickly → quickli* (note the imperfect, non-word
  result). It can also over-merge: *university* and *universe* both stem to
  *univers*.
- **Lemmatization** uses a dictionary and part-of-speech to find the true base
  form — *ran → run* — which stemming's rules miss. It is more accurate and more
  expensive.

After stemming, the sentence becomes the terms that actually land in the index:

```
["cat", "run", "quickli"]
```

## The through-line

The original seven-word sentence became three index terms. Each step traded
precision for recall: lowercasing, stop-word removal, and stemming all make *more*
queries match, at the risk of occasionally matching the wrong thing. Those three
terms are the atoms every later lesson operates on — the inverted index stores
them (1.2), TF-IDF and BM25 weight them (1.3–1.4), and the quality of this
pipeline quietly caps how good retrieval can ever be.

## Ties to

- Feeds: the inverted index (Lesson 1.2) and BM25 (Lesson 1.4).
- Lab: supports Lab 1.1.
