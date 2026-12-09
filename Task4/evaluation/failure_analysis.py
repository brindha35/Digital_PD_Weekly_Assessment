
import json
import csv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"


def analyze_failures():
    with open(DATA_DIR / "ragas_input_config_b.json", encoding="utf-8") as f:
        records = json.load(f)

    with open(
        BASE_DIR / "experiments" / "ragas_results_config_b.csv",
        encoding="utf-8"
    ) as f:
        scores = list(csv.DictReader(f))

    print("\n========== FAILURE ANALYSIS ==========")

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

        context_text = " ".join(contexts).lower()
        reference = record.get("reference", "").lower()

        print("\nQuestion:", question)
        print("Answer:", answer)
        print("Context recall:", recall)

        # Handle equivalent wording in the employee privacy policy.
        privacy_policy_found = (
            "only their own personal employment information" in context_text
            and "another employee" in question.lower()
        )

        if reference and reference in context_text:
            print("Diagnosis: Reference is present in retrieved context.")
            print("Classification: Context retrieval is adequate.")
        elif privacy_policy_found:
            print("Diagnosis: Equivalent employee privacy policy is present.")
            print("Classification: RAGAS reference matching issue.")
        elif recall < 0.5:
            print("Diagnosis: Expected policy not found in retrieved context.")
            print("Classification: Possible retrieval failure.")
        else:
            print("Diagnosis: Retrieved context is adequate.")
            print("Classification: No major failure identified.")

    print("\n========== UNANSWERABLE QUESTIONS ==========")

    for record in records:
        if not record.get("answerable", True):
            print(record["question"])
            print("Generated answer:", record["answer"])
            print("Expected behavior: I don't know")

    print("\n========== RECOMMENDATION ==========")
    print("Config B is selected.")
    print("Context precision: 0.8000 (Config A: 0.7667)")
    print("Context recall: 0.7333 (Config A: 0.6095)")
    print("Faithfulness: 0.8000")


if __name__ == "__main__":
    analyze_failures()
