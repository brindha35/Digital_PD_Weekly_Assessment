
import json
import re
from pathlib import Path
from rank_bm25 import BM25Okapi

# Task1 chunks location
BASE_DIR = Path(__file__).resolve().parent.parent
CHUNKS_FILE = BASE_DIR / "Task1" / "output" / "chunks.json"

with open(CHUNKS_FILE, "r", encoding="utf-8") as file:
    chunks = json.load(file)


def tokenize(text):
    return re.findall(r"[a-zA-Z0-9-]+", text.lower())


# Build BM25 index using all chunks
tokenized_chunks = [
    tokenize(chunk.get("text", ""))
    for chunk in chunks
]

bm25_index = BM25Okapi(tokenized_chunks)


def bm25_search(query, k=20):
    """
    Search documents using BM25 keyword ranking.
    """
    query_tokens = tokenize(query)

    scores = bm25_index.get_scores(query_tokens)

    ranked_indices = sorted(
        range(len(scores)),
        key=lambda i: scores[i],
        reverse=True
    )

    results = []

    for index in ranked_indices[:k]:
        result = chunks[index].copy()
        result["score"] = float(scores[index])
        result["chunk_index"] = index
        results.append(result)

    return results


if __name__ == "__main__":
    query = "employee leave policy"

    results = bm25_search(query, k=5)

    for result in results:
        print("\nScore:", result["score"])
        print("Source:", result["source"])
        print("Text:", result["text"][:200])
