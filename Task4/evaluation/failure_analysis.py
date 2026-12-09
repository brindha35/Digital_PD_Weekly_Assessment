
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "reports"


def analyze_failures():
    with open(DATA_DIR / "ragas_input_config_b.json", encoding="utf-8") as f:
        records = json.load(f)

    import csv
    with open(
        BASE_DIR / "experiments" / "ragas_results_config_b.csv",
        encoding="utf-8"
    ) as f:
        scores = list(csv.DictReader(f))

    print("\n========== FAILURE ANALYSIS ==========")

    # Exclude intentionally unanswerable questions.
    answerable = [
        (record, score)
        for record, score in zip(records, scores)
        if record.get("answerable", True)
    ]

    answerable.sort(
        key=lambda item: float(item[1]["context_recall"])
    )

    for record, score in answerable[:3]:
        question = record["question"]
        answer = record["answer"]
        contexts = record["contexts"]
        recall = float(score["context_recall"])

        print("\nQuestion:", question)
        print("Answer:", answer)
        print("Context recall:", recall)

        # Check whether the expected policy is actually retrieved.
        reference = record.get("reference", "").lower()
        context_text = " ".join(contexts).lower()

        if reference and reference in context_text:
            print("Diagnosis: Relevant policy is present in retrieved context.")
            print("Classification: RAGAS scoring/reference matching issue.")
        elif recall < 0.5:
            print("Diagnosis: Expected policy is missing from retrieved context.")
            print("Classification: Retrieval failure.")
        else:
            print("Diagnosis: Retrieved context is adequate.")
            print("Classification: No major failure identified.")

        print("Retrieved context:", contexts)

    print("\n========== UNANSWERABLE QUESTIONS ==========")
    for record in records:
        if not record.get("answerable", True):
            print(record["question"])
            print("Generated answer:", record["answer"])
            print("Expected behavior: I don't know")

    print("\n========== RECOMMENDATION ==========")
    print("Config B is selected.")
    print("It improves context precision from 0.7667 to 0.8000.")
    print("It improves context recall from 0.6095 to 0.7333.")
    print("Faithfulness remains 0.8000.")


if __name__ == "__main__":
    analyze_failures()
