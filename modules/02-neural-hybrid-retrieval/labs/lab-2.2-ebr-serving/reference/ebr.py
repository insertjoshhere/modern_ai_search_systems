"""Lab 2.2 reference solution — Embedding-Based Retrieval serving trade-offs.

Reproduces the two headline findings from Airbnb's EBR write-up using a small
synthetic dataset so it runs offline with only numpy:

  1. Euclidean distance produces more *balanced* IVF clusters than dot product,
     when listing features are count-based (magnitude carries information).
  2. Choosing an ANN index is a trade-off, not a recall contest: a graph index
     ("HNSW-like") can win on recall yet lose once frequent updates and
     filtered queries enter the picture.

Nothing here is production ANN code. The indexes are deliberately tiny, readable
stand-ins whose behavior mirrors the real ones for teaching purposes.

Run:  python ebr.py
"""
from __future__ import annotations

import time
from dataclasses import dataclass

import numpy as np

from data import make_dataset


# --------------------------------------------------------------------------- #
# Similarity functions
# --------------------------------------------------------------------------- #
def normalize(x: np.ndarray) -> np.ndarray:
    """L2-normalize rows (used to turn dot product into cosine)."""
    norms = np.linalg.norm(x, axis=-1, keepdims=True)
    return x / np.clip(norms, 1e-12, None)


def assign_clusters(vectors: np.ndarray, centroids: np.ndarray, metric: str) -> np.ndarray:
    """Assign each vector to its nearest centroid under the given metric.

    metric="euclidean": nearest centroid by L2 distance.
    metric="dot":       most-similar centroid by dot product (magnitude matters).
    """
    if metric == "euclidean":
        # (N, 1, D) - (1, K, D) -> (N, K) squared distances
        d = ((vectors[:, None, :] - centroids[None, :, :]) ** 2).sum(axis=-1)
        return d.argmin(axis=1)
    elif metric == "dot":
        sims = vectors @ centroids.T  # (N, K)
        return sims.argmax(axis=1)
    raise ValueError(f"unknown metric: {metric}")


# --------------------------------------------------------------------------- #
# Finding 1: cluster balance under dot product vs. Euclidean
# --------------------------------------------------------------------------- #
def kmeans(vectors: np.ndarray, k: int, metric: str, iters: int = 25, seed: int = 0):
    """Minimal Lloyd-style k-means under either metric. Returns (centroids, labels)."""
    rng = np.random.default_rng(seed)
    centroids = vectors[rng.choice(len(vectors), size=k, replace=False)].copy()
    labels = np.zeros(len(vectors), dtype=int)
    for _ in range(iters):
        labels = assign_clusters(vectors, centroids, metric)
        for c in range(k):
            members = vectors[labels == c]
            if len(members) > 0:
                centroids[c] = members.mean(axis=0)
    return centroids, labels


def balance_report(labels: np.ndarray, k: int) -> dict:
    sizes = np.bincount(labels, minlength=k)
    return {
        "sizes": sizes,
        "max": int(sizes.max()),
        "min": int(sizes.min()),
        "std": float(sizes.std()),
        "imbalance_ratio": float(sizes.max() / max(sizes.min(), 1)),
    }


# --------------------------------------------------------------------------- #
# ANN indexes: tiny, readable stand-ins
# --------------------------------------------------------------------------- #
@dataclass
class IVFIndex:
    """Inverted-file index: cluster once, search only the nearest `nprobe` lists.

    Mirrors the article's serving story: cluster assignments behave like a
    standard filter, and updates are cheap (reassign one vector's list).
    """
    centroids: np.ndarray
    labels: np.ndarray
    vectors: np.ndarray
    metric: str

    def search(self, query: np.ndarray, k: int, nprobe: int, allowed: np.ndarray | None = None):
        # pick nearest clusters to the query
        if self.metric == "euclidean":
            cd = ((self.centroids - query) ** 2).sum(axis=1)
            probe = np.argsort(cd)[:nprobe]
        else:
            cd = self.centroids @ query
            probe = np.argsort(-cd)[:nprobe]
        cand = np.where(np.isin(self.labels, probe))[0]
        if allowed is not None:
            cand = cand[np.isin(cand, allowed)]
        if len(cand) == 0:
            return np.array([], dtype=int)
        scores = _score(self.vectors[cand], query, self.metric)
        order = np.argsort(-scores)[:k]
        return cand[order]

    def update(self, idx: int, new_vector: np.ndarray) -> float:
        """Reassign a single listing. Returns elapsed seconds (cheap for IVF)."""
        t0 = time.perf_counter()
        self.vectors[idx] = new_vector
        self.labels[idx] = assign_clusters(new_vector[None, :], self.centroids, self.metric)[0]
        return time.perf_counter() - t0


@dataclass
class GraphIndex:
    """HNSW-like stand-in: exhaustive top-k to emulate a high-recall graph index.

    We don't implement the navigable-small-world graph; we emulate its
    *properties* for the trade-off discussion: excellent recall, but a rebuild
    cost on update and no natural way to pre-filter, so filtering happens after
    retrieval (and can starve the result set).
    """
    vectors: np.ndarray
    metric: str

    def search(self, query: np.ndarray, k: int, allowed: np.ndarray | None = None,
               ef: int | None = None):
        """Retrieve top-k.

        A real graph index explores a bounded candidate list of size `ef` and
        can only *post-filter* those candidates — it cannot restrict the graph
        walk to the allowed set. We emulate that: take the top-`ef` by score
        first, then drop anything outside `allowed`. With a selective filter
        this starves the result set, exactly the failure the article describes.
        """
        scores = _score(self.vectors, query, self.metric)
        order = np.argsort(-scores)
        if ef is not None:
            order = order[:ef]
        if allowed is not None:
            allowed_set = set(allowed.tolist())
            order = np.array([i for i in order if i in allowed_set], dtype=int)
        return order[:k]

    def update(self, idx: int, new_vector: np.ndarray) -> float:
        """Emulate graph re-linking cost: touch many neighbors on each update."""
        t0 = time.perf_counter()
        self.vectors[idx] = new_vector
        # emulate neighbor re-linking work proportional to the index size
        _ = _score(self.vectors, new_vector, self.metric)
        return time.perf_counter() - t0


def _score(vectors: np.ndarray, query: np.ndarray, metric: str) -> np.ndarray:
    if metric == "euclidean":
        return -((vectors - query) ** 2).sum(axis=1)  # higher is better
    return vectors @ query


def exact_topk(vectors: np.ndarray, query: np.ndarray, k: int, metric: str,
               allowed: np.ndarray | None = None) -> np.ndarray:
    scores = _score(vectors, query, metric)
    order = np.argsort(-scores)
    if allowed is not None:
        allowed_set = set(allowed.tolist())
        order = np.array([i for i in order if i in allowed_set], dtype=int)
    return order[:k]


def recall_at_k(got: np.ndarray, truth: np.ndarray) -> float:
    if len(truth) == 0:
        return 1.0
    return len(set(got.tolist()) & set(truth.tolist())) / len(truth)


# --------------------------------------------------------------------------- #
# Driver
# --------------------------------------------------------------------------- #
def main() -> None:
    ds = make_dataset(seed=42)
    listings, queries, filters = ds.listings, ds.queries, ds.listing_region
    k_clusters = 16
    topk = 10
    nprobe = 4

    print("=" * 70)
    print("Finding 1: cluster balance — dot product vs. Euclidean")
    print("=" * 70)
    for metric in ("dot", "euclidean"):
        _, labels = kmeans(listings, k_clusters, metric=metric, seed=1)
        rep = balance_report(labels, k_clusters)
        print(f"\n[{metric:>9}]  cluster sizes: {rep['sizes'].tolist()}")
        print(f"            max/min imbalance ratio = {rep['imbalance_ratio']:.2f}  "
              f"(std={rep['std']:.1f})")
    print("\n-> Euclidean should give a lower imbalance ratio (more even clusters),"
          "\n   because dot product ignores magnitude and our features are counts.\n")

    print("=" * 70)
    print("Finding 2: ANN trade-off — graph (HNSW-like) vs. IVF")
    print("=" * 70)
    metric = "euclidean"
    centroids, labels = kmeans(listings, k_clusters, metric=metric, seed=1)
    ivf = IVFIndex(centroids, labels.copy(), listings.copy(), metric)
    graph = GraphIndex(listings.copy(), metric)

    # Unfiltered recall vs. exact search
    ivf_recall, graph_recall = [], []
    for q in queries:
        truth = exact_topk(listings, q, topk, metric)
        ivf_recall.append(recall_at_k(ivf.search(q, topk, nprobe), truth))
        graph_recall.append(recall_at_k(graph.search(q, topk), truth))
    print(f"\nUnfiltered recall@{topk}:  graph={np.mean(graph_recall):.3f}   "
          f"IVF(nprobe={nprobe})={np.mean(ivf_recall):.3f}")
    print("-> The graph index wins on raw recall (this is why it looks best first).")

    # Update cost
    rng = np.random.default_rng(7)
    idxs = rng.choice(len(listings), size=50, replace=False)
    ivf_t = sum(ivf.update(i, listings[i] * rng.uniform(0.8, 1.2)) for i in idxs)
    graph_t = sum(graph.update(i, listings[i] * rng.uniform(0.8, 1.2)) for i in idxs)
    print(f"\nUpdate cost for 50 listing changes:  graph={graph_t*1e3:.1f} ms   "
          f"IVF={ivf_t*1e3:.1f} ms")
    print("-> Airbnb updates price/availability constantly; the graph index pays"
          "\n   far more per update (and its memory grows), eroding its advantage.")

    # Filtered queries (selective geographic filter).
    # The graph index explores a bounded candidate list (ef) and post-filters;
    # IVF probes clusters and intersects with the allowed set directly.
    ef = 50
    ivf_f, graph_f = [], []
    for q, region in zip(queries, ds.query_region):
        allowed = np.where(filters == region)[0]
        truth = exact_topk(listings, q, topk, metric, allowed=allowed)
        ivf_f.append(recall_at_k(ivf.search(q, topk, nprobe, allowed=allowed), truth))
        graph_f.append(recall_at_k(graph.search(q, topk, allowed=allowed, ef=ef), truth))
    print(f"\nFiltered recall@{topk} (selective geo filter, graph ef={ef}):")
    print(f"    graph={np.mean(graph_f):.3f}   IVF={np.mean(ivf_f):.3f}")
    print("-> IVF treats the cluster list as just another filter, so filtered")
    print("   retrieval stays strong. The graph explores a fixed candidate list")
    print("   and post-filters, so a selective filter starves its results.")
    print("   Recall on *unfiltered* queries alone would have picked the wrong index.\n")


if __name__ == "__main__":
    main()
