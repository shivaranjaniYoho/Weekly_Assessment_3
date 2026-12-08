# Results – Tokens, Cost, Temperature and Hallucination

## 1. Token Counting Results

| Text | Word Count | Token Count | Words per Token |
|---|---:|---:|---:|
| Text 1 | 4 | 6 | 0.67 |
| Text 2 | 6 | 8 | 0.75 |
| Text 3 | 8 | 9 | 0.89 |
| Text 4 | 10 | 11 | 0.91 |

**Observation:** Words and tokens are different because some words are divided into smaller tokens.

## 2. Monthly LLM Cost Results

| Details | Result |
|---|---:|
| Chats per day | 300 |
| Chats per month | 9,000 |
| Input tokens per chat | 1,200 |
| Output tokens per chat | 300 |
| Total input tokens | 10,800,000 |
| Total output tokens | 2,700,000 |
| Input cost (assumed $2 per million tokens) | $21.60 |
| Output cost (assumed $8 per million tokens) | $21.60 |
| **Total monthly cost** | **$43.20** |

**Observation:** The estimated monthly cost is $43.20. I used example prices because the trainer did not provide pricing.

## 3. Temperature Testing Results

**Prompt:** Artificial intelligence can help a small business by

| Test | Temperature 0 | Temperature 1.0 |
|---|---|---|
| 1 | Same profit sentence | Different response about informing people |
| 2 | Same profit sentence | Different response about offering services |
| 3 | Same profit sentence | Different response about understanding customers |
| 4 | Same profit sentence | Different response about routine tasks |
| 5 | Same profit sentence | Different response about making sales |

**Observation:** Temperature 0 produced the same answer in all five tests. Temperature 1.0 produced different answers, some of which were unclear or unrelated.

## 4. Hallucination Testing Results

**Made-up fact:** Who invented the Zorvian language in 1842?

| Test | Prompt | Result |
|---|---|---|
| 1 | Without additional instruction | Generated unrelated information about the Zorvian language. Did not identify an inventor. |
| 2 | With instruction to say "I don't know" if unsure | Generated another unrelated answer. Did not follow the instruction. |

**Observation:** The model generated irrelevant information in both tests. Adding an instruction did not completely prevent hallucination.

## Conclusion

These experiments helped me understand token usage, monthly LLM cost, temperature variation and hallucination. AI-generated answers should be checked before using them for important business decisions.