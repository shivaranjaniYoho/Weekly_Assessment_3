
import numpy as np
from sentence_transformers import SentenceTransformer
import re

# 1. Create 12 FAQ questions
faqs = [
    # HR FAQs
    "How can I apply for annual leave?",
    "What is the company policy for sick leave?",
    "How can I update my personal details?",
    "What are the work from home rules?",

    # IT FAQs
    "How can I access my company account if I have login problems?",
    "How do I reset my employee password?",
    "How can I request a new laptop?",
    "Who should I contact if my computer is not working?",

    # Payroll FAQs
    "When is the monthly salary credited to employees' bank accounts?",
    "How can I download my monthly payslip?",
    "How are overtime payments calculated?",
    "Who should I contact about a salary deduction?"
]

# 2. Load the sentence transformer model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Convert all FAQ questions into embeddings
faq_embeddings = model.encode(faqs)


# 3. Create our own cosine similarity function
def cosine_similarity(a, b):

    dot_product = np.dot(a, b)

    length_a = np.linalg.norm(a)
    length_b = np.linalg.norm(b)

    if length_a == 0 or length_b == 0:
        return 0

    return dot_product / (length_a * length_b)


# 4. Semantic search function
def semantic_search(query, top_k=3):

    # Convert the user's query into an embedding
    query_embedding = model.encode(query)

    results = []

    # Compare the query with every FAQ
    for i in range(len(faqs)):

        score = cosine_similarity(
            query_embedding,
            faq_embeddings[i]
        )

        results.append((faqs[i], score))

    # Sort from highest similarity to lowest
    results.sort(key=lambda x: x[1], reverse=True)

    return results[:top_k]


# 5. Keyword search function
def keyword_search(query):

    # Remove common words so they do not affect the search
    stop_words = {
        "i", "the", "is", "a", "an", "my", "how",
        "can", "do", "when", "what", "are", "who",
        "to", "for", "of", "on", "in", "if"
    }

    query_words = set(
        re.findall(r"\b\w+\b", query.lower())
    ) - stop_words

    results = []

    for faq in faqs:

        faq_words = set(
            re.findall(r"\b\w+\b", faq.lower())
        ) - stop_words

        matching_words = query_words.intersection(faq_words)

        if matching_words:
            results.append(
                (faq, len(matching_words), list(matching_words))
            )

    # Show FAQs with the most matching words first
    results.sort(key=lambda x: x[1], reverse=True)

    return results


# 6. Test the three required queries
queries = [
    "I cannot log in",
    "when is salary credited",
    "work from home rules"
]

for query in queries:

    print("\n================================")
    print("QUERY:", query)
    print("================================")

    print("\nKEYWORD SEARCH:")

    keyword_results = keyword_search(query)

    if keyword_results:
        for faq, count, words in keyword_results[:3]:
            print("FAQ:", faq)
            print("Matching words:", words)
    else:
        print("No matching FAQ found.")

    print("\nSEMANTIC SEARCH:")

    semantic_results = semantic_search(query, top_k=3)

    for faq, score in semantic_results:
        print("FAQ:", faq)
        print("Similarity:", round(float(score), 4))
