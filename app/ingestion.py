\
import json
from pathlib import Path

from app.document_loader import load_document
from app.chunking import create_chunks
from app.hashing import calculate_file_hash
from app.metadata import add_metadata


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "output"

REGISTRY_FILE = OUTPUT_DIR / "index_registry.json"
CHUNKS_FILE = OUTPUT_DIR / "chunks.json"


def read_registry():
    OUTPUT_DIR.mkdir(exist_ok=True)

    if REGISTRY_FILE.exists():
        with open(REGISTRY_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    return {}


def save_json(path, data):
    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


def ingest_documents():
    registry = read_registry()

    new_chunks = []
    changed_sources = []

    indexed_count = 0
    skipped_count = 0

    for file_path in DATA_DIR.rglob("*"):

        if not file_path.is_file():
            continue

        if file_path.suffix.lower() not in [
            ".pdf", ".docx", ".xlsx", ".xlsm"
        ]:
            continue

        file_name = file_path.name
        current_hash = calculate_file_hash(file_path)

        if registry.get(file_name) == current_hash:
            print(f"SKIPPED | {file_name} | Unchanged")
            skipped_count += 1
            continue

        documents = load_document(file_path)
        chunks = create_chunks(documents)
        chunks = add_metadata(chunks)

        new_chunks.extend(chunks)
        changed_sources.append(file_name)

        registry[file_name] = current_hash
        indexed_count += 1

        print(f"INDEXED | {file_name} | {len(chunks)} chunks")

    save_json(REGISTRY_FILE, registry)

    existing_chunks = []

    if CHUNKS_FILE.exists():
        with open(CHUNKS_FILE, "r", encoding="utf-8") as file:
            existing_chunks = json.load(file)

    existing_chunks = [
        chunk for chunk in existing_chunks
        if chunk["source"] not in changed_sources
    ]

    final_chunks = existing_chunks + new_chunks

    save_json(CHUNKS_FILE, final_chunks)

    print("\nIngestion completed.")
    print(f"Files indexed: {indexed_count}")
    print(f"Files skipped: {skipped_count}")
    print(f"Total chunks: {len(final_chunks)}")


if __name__ == "__main__":
    ingest_documents()
