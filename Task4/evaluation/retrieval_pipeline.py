
import re
from pathlib import Path
from rank_bm25 import BM25Okapi
from sentence_transformers import CrossEncoder

BASE_DIR = Path(__file__).resolve().parent.parent
POLICY_DIR = BASE_DIR.parent / "Task3" / "data" / "policies"

RERANKER_MODEL = "cross-encoder/ms-marco-MiniLM-L-6-v2"


def load_documents():
    documents = []

    for path in POLICY_DIR.glob("*.txt"):
        role = (
            "hr" if path.name == "hr_salary_policy.txt"
            else "employee"
        )

        documents.append({
            "source": path.name,
            "content": path.read_text(encoding="utf-8"),
            "allowed_role": role
        })

    return documents


def create_chunks(chunk_size=40, overlap=10, role="employee"):
    chunks = []

    for document in load_documents():

        # Preserve HR-only access
        if (
            document["allowed_role"] == "hr"
            and role.lower() != "hr"
        ):
            continue

        words = document["content"].split()

        start = 0

        while start < len(words):
            end = start + chunk_size

            chunks.append({
                "source": document["source"],
                "text": " ".join(words[start:end])
            })

            start += chunk_size - overlap

    return chunks


def tokenize(text):
    return re.findall(r"[a-zA-Z0-9]+", text.lower())


def retrieve(query, chunks, k=3, use_reranker=False):

    if not chunks:
        return []

    tokenized_chunks = [
        tokenize(chunk["text"]) for chunk in chunks
    ]

    bm25 = BM25Okapi(tokenized_chunks)
    scores = bm25.get_scores(tokenize(query))

    ranked = sorted(
        zip(chunks, scores),
        key=lambda item: item[1],
        reverse=True
    )
    query_tokens = set(tokenize(query))

    candidates = [
        chunk for chunk, score in ranked[:max(k * 3, k)]
        if query_tokens.intersection(tokenize(chunk["text"]))
    ]

    if use_reranker and candidates:
        reranker = CrossEncoder(RERANKER_MODEL)

        pairs = [
            (query, chunk["text"])
            for chunk in candidates
        ]

        rerank_scores = reranker.predict(pairs)

        candidates = [
            chunk for chunk, score in sorted(
                zip(candidates, rerank_scores),
                key=lambda item: item[1],
                reverse=True
            )
        ]

    return candidates[:k]


if __name__ == "__main__":

    chunks = create_chunks(chunk_size=40)

    print("Total chunks:", len(chunks))

    results = retrieve(
        "How many annual leave days do employees receive?",
        chunks,
        k=3
    )

    for result in results:
        print("\nSource:", result["source"])
        print("Content:", result["text"])
