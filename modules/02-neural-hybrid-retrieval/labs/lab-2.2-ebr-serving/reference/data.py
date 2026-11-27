"""Synthetic dataset for Lab 2.2.

We fabricate "listing" and "query" embeddings that imitate the salient property
from Airbnb's EBR write-up: many listing features are *count-based* (historical
engagement, review counts, etc.), so vector **magnitude** carries real
information. That is what makes dot product and Euclidean distance behave
differently when clustering.

The data is grouped into geographic regions so we can also demonstrate filtered
retrieval. Everything is numpy-only and deterministic given a seed.
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np

N_LISTINGS = 2000
N_QUERIES = 200
DIM = 16
N_REGIONS = 40  # many regions => each geo filter selects a small slice (~50 listings)


@dataclass
class Dataset:
    listings: np.ndarray        # (N_LISTINGS, DIM) count-based embeddings
    queries: np.ndarray         # (N_QUERIES, DIM)
    listing_region: np.ndarray  # (N_LISTINGS,) region id per listing
    query_region: np.ndarray    # (N_QUERIES,) region id per query


def make_dataset(seed: int = 42) -> Dataset:
    rng = np.random.default_rng(seed)

    # Each region has a "theme" direction in feature space.
    region_dirs = rng.normal(size=(N_REGIONS, DIM))
    region_dirs = region_dirs / np.linalg.norm(region_dirs, axis=1, keepdims=True)

    listing_region = rng.integers(0, N_REGIONS, size=N_LISTINGS)

    # Popularity scales the magnitude: a few very popular listings, many small.
    # A heavy-tailed (lognormal) popularity makes magnitudes span a wide range,
    # which is exactly what unbalances dot-product clusters.
    popularity = rng.lognormal(mean=0.0, sigma=1.0, size=N_LISTINGS)

    base = region_dirs[listing_region]
    noise = 0.35 * rng.normal(size=(N_LISTINGS, DIM))
    listings = (base + noise) * popularity[:, None]
    # Count-based features are non-negative; shift/clip to emphasize magnitude.
    listings = np.clip(listings + 1.0, 0.0, None)

    query_region = rng.integers(0, N_REGIONS, size=N_QUERIES)
    q_base = region_dirs[query_region]
    q_noise = 0.35 * rng.normal(size=(N_QUERIES, DIM))
    queries = np.clip(q_base + q_noise + 1.0, 0.0, None)

    return Dataset(
        listings=listings.astype(np.float64),
        queries=queries.astype(np.float64),
        listing_region=listing_region,
        query_region=query_region,
    )
