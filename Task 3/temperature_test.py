
from openai import OpenAI

client = OpenAI()

prompt = """
Write a short paragraph about how artificial
intelligence can help a small business.
Include three benefits.
"""

# Test with temperature 0
print("\n========== TEMPERATURE 0 ==========")

for i in range(1, 6):

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0,
        max_tokens=150
    )

    print("\nTest", i)
    print(response.choices[0].message.content)


# Test with temperature 1.0
print("\n========== TEMPERATURE 1.0 ==========")

for i in range(1, 6):

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=1.0,
        max_tokens=150
    )

    print("\nTest", i)
    print(response.choices[0].message.content)
