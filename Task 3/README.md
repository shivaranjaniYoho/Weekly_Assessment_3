# Tokens, Cost, Temperature and Hallucination

## 1. Token Counting

I used Python and the tiktoken library to count tokens in four different texts.

I also calculated words per token. I noticed that words and tokens are not always the same because some words can be divided into smaller tokens.

## 2. Monthly Cost Estimation

I calculated the monthly cost based on 300 chats per day, with 1200 input tokens and 300 output tokens per chat.

As the trainer did not provide prices, I used example prices:
- Input: $2 per million tokens
- Output: $8 per million tokens

The estimated monthly cost was **$43.20**.

## 3. Temperature Testing

I tested the same prompt five times with temperature 0 and five times with temperature 1.0 using the DistilGPT2 model.

At temperature 0, all five answers were the same.

At temperature 1.0, the answers were different. Some answers were not clear or fully related to the question.

I learned that temperature affects the variation in AI-generated answers.

## 4. Hallucination Testing

I asked the model about a made-up language called Zorvian.

First, I asked the question without any additional instruction. Then I asked the same question with an instruction to say "I don't know" if unsure.

The model generated unrelated content in both tests.

This showed me that instructions do not completely prevent incorrect AI responses.

## Conclusion

Through this assignment, I learned how to count tokens, estimate monthly LLM costs, compare temperature settings and test hallucinations.

I also understood that AI responses should be checked before using them for important business decisions.

**Tools used:** Python, VS Code, Google Colab, tiktoken and Hugging Face Transformers.