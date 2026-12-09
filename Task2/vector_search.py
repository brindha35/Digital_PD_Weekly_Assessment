
import json
from pathlib import Path

import chromadb
from sentence_transformers import SentenceTransformer

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
CHUNKS_FILE = BASE_DIR / "Task1" / "output" / "chunks.json"
DB_PATH = BASE_DIR / "Task2" / "output" / "chroma_db"

# Load Task1 chunks
with open(CHUNKS_FILE, "r", encoding="utf-8") as file:
    chunks = json.load(file)

# Load embedding model
print("Loading embedding model...")
model = SentenceTransformer("all-MiniLM-L6-v2")

# Create persistent ChromaDB
client = chromadb.PersistentClient(path=str(DB_PATH))

# Create collection
collection = client.get_or_create_collection(
    name="task2_vector_index",
    metadata={"hnsw:space": "cosine"}
)


def build_vector_index():
    """Build vector index using the same Task1 chunks."""

    print("Building vector index...")

    # Convert document text into embeddings
    texts = [chunk.get("text", "") for chunk in chunks]

    embeddings = model.encode(
        texts,
        show_progress_bar=True
    ).tolist()

    ids = [str(i) for i in range(len(chunks))]

    metadatas = [
        {
            "source": chunk.get("source", ""),
            "page_or_section": chunk.get("page_or_section", ""),
            "chunk_index": i
        }
        for i, chunk in enumerate(chunks)
    ]

    # Insert or update documents
    collection.upsert(
        ids=ids,
        documents=texts,
        embeddings=embeddings,
        metadatas=metadatas
    )

    print("Vector index built successfully!")
    print("Total indexed chunks:", collection.count())


def vector_search(query, k=20):
    """Search documents using vector similarity."""

    query_embedding = model.encode([query]).tolist()

    results = collection.query(
        query_embeddings=query_embedding,
        n_results=min(k, collection.count())
    )

    output = []

    for i in range(len(results["ids"][0])):
        chunk_index = results["metadatas"][0][i]["chunk_index"]

        result = chunks[chunk_index].copy()
        result["score"] = float(results["distances"][0][i])
        result["chunk_index"] = chunk_index

        output.append(result)

    return output


if __name__ == "__main__":

    build_vector_index()

    query = "What are the rules for employee leave?"

    results = vector_search(query, k=5)

    print("\nTop 5 Vector Search Results:")

    for result in results:
        print("\nDistance:", result["score"])
        print("Source:", result["source"])
        print("Text:", result["text"][:200])
