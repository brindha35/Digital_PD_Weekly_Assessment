# Task 2: Hybrid Search and Reranking

## 1. Overview

This task implements an advanced search system for enterprise document retrieval using BM25, Vector Search, Hybrid Search, and Cross-Encoder Reranking.

The system uses the document chunks generated in Task 1.

## 2. Project Structure

```text
Task2/
│
├── data/
├── output/
│   ├── chroma_db/
│   └── evaluation_results.json
│
├── bm25_search.py
├── vector_search.py
├── hybrid_search.py
├── reranker.py
├── evaluate.py
├── questions.json
└── README.md
```

## 3. Technologies Used

- Python
- Rank-BM25
- Sentence Transformers
- ChromaDB
- Cross-Encoder
- JSON

## 4. Search Methods

### BM25 Search

Uses keyword-based ranking to retrieve relevant document chunks.

### Vector Search

Uses the `all-MiniLM-L6-v2` embedding model and ChromaDB to retrieve semantically similar chunks.

### Hybrid Search

Combines BM25 and Vector Search using Reciprocal Rank Fusion (RRF).

The RRF formula:

`RRF Score = Σ (weight / (60 + rank))`

### Cross-Encoder Reranking

Uses `cross-encoder/ms-marco-MiniLM-L-6-v2` to rerank the top 20 hybrid search results and retain the top 5 results.

## 5. Evaluation

A dataset of 10 evaluation questions was created with relevant chunk indices.

The evaluation metric used is Hit Rate @3.

A question is counted as a hit when at least one relevant chunk appears in the top 3 search results.

## 6. Evaluation Results

| Search Method | Hits | Hit Rate @3 |
|---|---:|---:|
| BM25 | 9/10 | 90% |
| Vector Search | 10/10 | 100% |
| Hybrid Search | 10/10 | 100% |
| Hybrid + Reranker | 10/10 | 100% |

## 7. Key Findings

- BM25 achieved a 90% hit rate.
- Vector Search achieved a 100% hit rate.
- Hybrid Search achieved a 100% hit rate.
- Hybrid Search with Cross-Encoder Reranking achieved a 100% hit rate.
- Hybrid Search and Hybrid + Reranker performed best on the evaluation dataset.

The evaluation relevance labels were reviewed against the actual document content to include all directly relevant chunks.

## 8. How to Run

Run these commands from the project root directory with the virtual environment activated.

Build the Vector Index:

```powershell
python .\Task2\vector_search.py
```

Run BM25 Search:

```powershell
python .\Task2\bm25_search.py
```

Run Hybrid Search:

```powershell
python .\Task2\hybrid_search.py
```

Run Reranking:

```powershell
python .\Task2\reranker.py
```

Run Evaluation:

```powershell
python .\Task2\evaluate.py
```

## 9. Output

Evaluation results are saved in:

`Task2/output/evaluation_results.json`

The ChromaDB vector index is stored in:

`Task2/output/chroma_db/`

## 10. Conclusion

The task successfully implements keyword search, semantic vector search, hybrid retrieval, and Cross-Encoder reranking.

Hybrid Search and Hybrid + Reranker achieved the highest measured Hit Rate @3 of 100% on the 10-question evaluation dataset.