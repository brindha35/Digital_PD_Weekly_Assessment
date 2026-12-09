
from sentence_transformers import CrossEncoder
from hybrid_search import hybrid_search

print("Loading Cross-Encoder model...")

# Cross-Encoder model
reranker_model = CrossEncoder(
    "cross-encoder/ms-marco-MiniLM-L-6-v2"
)


def rerank_search(query, retrieve_k=20, keep_k=5, alpha=0.5):
    """
    Retrieve top 20 using hybrid search.
    Rerank candidates using Cross-Encoder.
    Return top 5 results.
    """

    # Step 1: Hybrid retrieval
    candidates = hybrid_search(
        query,
        k=retrieve_k,
        alpha=alpha
    )

    if not candidates:
        return []

    # Step 2: Prepare query-document pairs
    pairs = [
        [query, result["text"]]
        for result in candidates
    ]

    # Step 3: Cross-Encoder scoring
    scores = reranker_model.predict(pairs)

    # Step 4: Attach reranking scores
    for result, score in zip(candidates, scores):
        result["rerank_score"] = float(score)

    # Step 5: Sort by reranking score
    reranked_results = sorted(
        candidates,
        key=lambda item: item["rerank_score"],
        reverse=True
    )

    # Step 6: Return top 5
    return reranked_results[:keep_k]


if __name__ == "__main__":

    query = "What are the rules for employee leave?"

    results = rerank_search(
        query,
        retrieve_k=20,
        keep_k=5
    )

    print("\nTop 5 Reranked Results:")

    for result in results:
        print("\nRerank Score:", result["rerank_score"])
        print("Source:", result["source"])
        print("Text:", result["text"][:200])
