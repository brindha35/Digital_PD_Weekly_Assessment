
import json
from pathlib import Path

from bm25_search import bm25_search
from vector_search import vector_search
from hybrid_search import hybrid_search
from reranker import rerank_search

BASE_DIR = Path(__file__).resolve().parent

CHUNKS_FILE = BASE_DIR.parent / "Task1" / "output" / "chunks.json"
QUESTIONS_FILE = BASE_DIR / "questions.json"
OUTPUT_FILE = BASE_DIR / "output" / "evaluation_results.json"


# Load questions
with open(QUESTIONS_FILE, "r", encoding="utf-8") as file:
    questions = json.load(file)

# Load chunks
with open(CHUNKS_FILE, "r", encoding="utf-8") as file:
    chunks = json.load(file)


def hit_at_3(results, relevant_indices):
    """
    Return 1 if at least one relevant chunk
    appears in the top 3 results.
    """
    top_indices = [
        result["chunk_index"]
        for result in results[:3]
    ]

    return int(
        any(index in relevant_indices for index in top_indices)
    )


def evaluate_method(method_name, search_function):
    hits = 0
    details = []

    print(f"\nEvaluating {method_name}...")

    for question in questions:
        query = question["question"]
        relevant = question["relevant_chunk_indices"]

        results = search_function(query)

        hit = hit_at_3(results, relevant)
        hits += hit

        details.append({
            "question_id": question["id"],
            "question": query,
            "hit_at_3": hit,
            "top_3_chunk_indices": [
                result["chunk_index"]
                for result in results[:3]
            ]
        })

        print(
            f"Question {question['id']}: "
            f"{'HIT' if hit else 'MISS'}"
        )

    return {
        "method": method_name,
        "hits": hits,
        "total_questions": len(questions),
        "hit_rate": round(hits / len(questions), 2),
        "details": details
    }


if __name__ == "__main__":

    results = []

    results.append(
        evaluate_method(
            "BM25",
            lambda q: bm25_search(q, k=20)
        )
    )

    results.append(
        evaluate_method(
            "Vector",
            lambda q: vector_search(q, k=20)
        )
    )

    results.append(
        evaluate_method(
            "Hybrid",
            lambda q: hybrid_search(q, k=20, alpha=0.5)
        )
    )

    results.append(
        evaluate_method(
            "Hybrid + Reranker",
            lambda q: rerank_search(
                q,
                retrieve_k=20,
                keep_k=5
            )
        )
    )

    print("\n========== FINAL HIT RATE @3 ==========")

    for result in results:
        print(
            f"{result['method']}: "
            f"{result['hits']}/{result['total_questions']} "
            f"({result['hit_rate'] * 100:.0f}%)"
        )

    OUTPUT_FILE.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(results, file, indent=4)

    print("\nResults saved to:", OUTPUT_FILE)
