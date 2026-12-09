
import json
from pathlib import Path

from config import CONFIG_A, CONFIG_B
from evaluation.retrieval_pipeline import create_chunks, retrieve
from evaluation.generate_answers import generate_answer

BASE_DIR = Path(__file__).resolve().parent.parent
GOLDEN_PATH = BASE_DIR / "data" / "golden_dataset.json"
OUTPUT_DIR = BASE_DIR / "data"


def build_data(config):
    with open(GOLDEN_PATH, "r", encoding="utf-8") as file:
        questions = json.load(file)

    all_records = []

    for item in questions:
        question = item["question"]
        role = item["role"]

        chunks = create_chunks(
            chunk_size=config["chunk_size"],
            overlap=config["chunk_overlap"],
            role=role
        )

        results = retrieve(
            question,
            chunks,
            k=3,
            use_reranker=config["reranker"]
        )

        contexts = [result["text"] for result in results]

        context_text = "\n\n".join(contexts)

        answer = generate_answer(question, context_text)

        record = {
            "question": question,
            "answer": answer,
            "contexts": contexts,
            "reference": item["ground_truth"],
            "ground_truth": item["ground_truth"],
            "source": item["source"],
            "role": role,
            "answerable": item["answerable"]
        }

        all_records.append(record)

        print(f'{item["id"]}: {answer[:100]}')

    output_path = OUTPUT_DIR / f'ragas_input_{config["name"].lower().replace(" ", "_")}.json'

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(all_records, file, indent=4, ensure_ascii=False)

    print(f"\n{config['name']} completed.")
    print("Questions processed:", len(all_records))
    print("Saved:", output_path)


if __name__ == "__main__":
    print("\n========== CONFIG A ==========")
    build_data(CONFIG_A)

    print("\n========== CONFIG B ==========")
    build_data(CONFIG_B)

    print("\nBoth configurations completed.")
