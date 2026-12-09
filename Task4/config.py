
CONFIG_A = {
    "name": "Config A",
    "chunk_size": 40,
    "chunk_overlap": 10,
    "reranker": False
}

CONFIG_B = {
    "name": "Config B",
    "chunk_size": 80,
    "chunk_overlap": 15,
    "reranker": True
}

METRICS = [
    "faithfulness",
    "answer_relevancy",
    "context_precision",
    "context_recall"
]

TOP_K = 3

OLLAMA_MODEL = "qwen2.5:3b"

EMBEDDING_MODEL = "nomic-embed-text"
