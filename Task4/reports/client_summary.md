# RAGAS Evaluation Report – Client Summary

## 1. Objective

The objective was to evaluate two Retrieval-Augmented Generation (RAG) configurations and identify the configuration that provides more reliable policy-based answers.

## 2. Configurations Tested

| Setting | Config A | Config B |
|---|---:|---:|
| Chunk size | 40 words | 80 words |
| Chunk overlap | 10 words | 15 words |
| Cross-encoder reranker | No | Yes |

Both configurations used the same local Qwen 2.5 3B generation model and embedding model.

## 3. Evaluation Results

| RAGAS Metric | Config A | Config B |
|---|---:|---:|
| Faithfulness | 0.8000 | 0.8000 |
| Answer Relevancy | 0.7303 | 0.7301 |
| Context Precision | 0.7667 | 0.8000 |
| Context Recall | 0.6095 | 0.7333 |

## 4. Key Findings

- Config B achieved better context precision and context recall.
- Context recall improved from 0.6095 to 0.7333.
- Context precision improved from 0.7667 to 0.8000.
- Faithfulness remained equal in both configurations.
- Answer relevancy was almost identical in both configurations.

Three intentionally unanswerable questions were tested. The system correctly responded with "I don't know" instead of inventing salary or payroll information.

One answerable question showed zero context recall despite the relevant policy being present in the retrieved context. This requires further investigation of metric/reference matching.

## 5. Recommendation

**Config B is the recommended configuration.**

Its larger chunks and cross-encoder reranking produced better retrieval quality while maintaining the same faithfulness score.

## 6. Business Impact

The selected configuration can help employees receive more relevant answers from company policies. Better context retrieval can reduce irrelevant responses and improve the usefulness of the internal policy assistant.

The system also demonstrated appropriate refusal behavior when requested information was not available.

## 7. Conclusion

Config B performed better overall on the retrieval metrics and is selected for the next development stage. Further testing should investigate the context recall scoring issue and validate performance on a larger dataset.