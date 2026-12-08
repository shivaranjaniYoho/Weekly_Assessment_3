
import tiktoken

# Four sample texts
texts = [
    "Hello, how are you?",
    "Artificial intelligence helps businesses save time.",
    "Machine learning can find patterns in company data.",
    "Using AI carefully can improve customer service and business decisions."
]

# Load the tokenizer
encoding = tiktoken.get_encoding("cl100k_base")

print("TOKEN COUNT RESULTS")
print("-------------------")

for i, text in enumerate(texts, start=1):

    words = len(text.split())

    tokens = encoding.encode(text)
    token_count = len(tokens)

    words_per_token = words / token_count

    print("\nText", i, ":", text)
    print("Word count:", words)
    print("Token count:", token_count)
    print("Words per token:", round(words_per_token, 2))
