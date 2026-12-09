
from bm25_search import bm25_search
from vector_search import vector_search


def hybrid_search(query, k=20, alpha=0.5):
    """
    Combine BM25 and Vector search using
    Weighted Reciprocal Rank Fusion.

    alpha:
        BM25 weight
        1 - alpha: Vector weight
    """

    if not 0 <= alpha <= 1:
        raise ValueError("alpha must be between 0 and 1")

    # Retrieve candidates from both search methods
    bm25_results = bm25_search(query, k=k)
    vector_results = vector_search(query, k=k)

    combined = {}

    # BM25 ranking
    for rank, result in enumerate(bm25_results, start=1):
        index = result["chunk_index"]

        if index not in combined:
            combined[index] = result.copy()
            combined[index]["rrf_score"] = 0.0

        combined[index]["rrf_score"] += alpha / (60 + rank)

    # Vector ranking
    for rank, result in enumerate(vector_results, start=1):
        index = result["chunk_index"]

        if index not in combined:
            combined[index] = result.copy()
            combined[index]["rrf_score"] = 0.0

        combined[index]["rrf_score"] += (1 - alpha) / (60 + rank)

    # Sort by combined RRF score
    ranked_results = sorted(
        combined.values(),
        key=lambda item: item["rrf_score"],
        reverse=True
    )

    return ranked_results[:k]


if __name__ == "__main__":

    query = "What are the rules for employee leave?"

    results = hybrid_search(query, k=5, alpha=0.5)

    print("\nTop 5 Hybrid Search Results:")

    for result in results:
        print("\nRRF Score:", result["rrf_score"])
        print("Source:", result["source"])
        print("Text:", result["text"][:200])
