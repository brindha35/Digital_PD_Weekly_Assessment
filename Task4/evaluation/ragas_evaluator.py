
import asyncio
import json
import pandas as pd
from pathlib import Path

from openai import OpenAI
from ragas.llms import llm_factory
from ragas.embeddings.base import embedding_factory
from ragas.metrics.collections import (
    Faithfulness,
    AnswerRelevancy,
    ContextPrecision,
    ContextRecall
)

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "experiments"

MODEL = "qwen2.5:3b"
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"


def create_models():
    client = OpenAI(
        api_key="ollama",
        base_url="http://localhost:11434/v1"
    )

    llm = llm_factory(
        MODEL,
        provider="openai",
        client=client
    )

    embeddings = embedding_factory(
        "huggingface",
        model=EMBEDDING_MODEL
    )

    return llm, embeddings


def load_records(config_name):
    path = DATA_DIR / f"ragas_input_{config_name}.json"

    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)


async def score_question(record, metrics):
    scores = {}

    metric_inputs = {
        "faithfulness": {
            "user_input": record["question"],
            "response": record["answer"],
            "retrieved_contexts": record["contexts"]
        },
        "answer_relevancy": {
            "user_input": record["question"],
            "response": record["answer"]
        },
        "context_precision": {
            "user_input": record["question"],
            "retrieved_contexts": record["contexts"],
            "reference": record["ground_truth"]
        },
        "context_recall": {
            "user_input": record["question"],
            "retrieved_contexts": record["contexts"],
            "reference": record["ground_truth"]
        }
    }

    for name, metric in metrics.items():
        try:
            result = await metric.ascore(**metric_inputs[name])
            scores[name] = result.value
            print(f"  {name}: {result.value:.4f}")
        except Exception as error:
            print(f"  Metric error ({name}): {error}")
            scores[name] = None

    return scores


async def evaluate_config(config_name, llm, embeddings):
    print(f"\n========== {config_name.upper()} ==========")

    records = load_records(config_name)

    metrics = {
        "faithfulness": Faithfulness(llm=llm),
        "answer_relevancy": AnswerRelevancy(
            llm=llm,
            embeddings=embeddings
        ),
        "context_precision": ContextPrecision(llm=llm),
        "context_recall": ContextRecall(llm=llm)
    }

    results = []

    for index, record in enumerate(records, start=1):
        print(f"\nQuestion {index}/{len(records)}")

        scores = await score_question(record, metrics)

        results.append({
            "question": record["question"],
            **scores
        })

    dataframe = pd.DataFrame(results)

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    output_path = OUTPUT_DIR / f"ragas_results_{config_name}.csv"
    dataframe.to_csv(output_path, index=False)

    print("\nMetric averages:")
    print(dataframe.drop(columns=["question"]).mean(numeric_only=True))

    print("\nSaved:", output_path)

    return dataframe


async def main():
    print("Connecting to local Ollama and embeddings...")

    llm, embeddings = create_models()

    print("LLM: OK")
    print("Embeddings: OK")

    config_a = await evaluate_config("config_a", llm, embeddings)
    config_b = await evaluate_config("config_b", llm, embeddings)

    metric_names = [
        "faithfulness",
        "answer_relevancy",
        "context_precision",
        "context_recall"
    ]

    comparison = pd.DataFrame({
        "Metric": metric_names,
        "Config A": [config_a[m].mean() for m in metric_names],
        "Config B": [config_b[m].mean() for m in metric_names]
    })

    comparison.to_csv(
        OUTPUT_DIR / "ragas_results.csv",
        index=False
    )

    print("\n========== FINAL RAGAS COMPARISON ==========")
    print(comparison.to_string(index=False))
    print("\nSaved: experiments/ragas_results.csv")


if __name__ == "__main__":
    asyncio.run(main())
