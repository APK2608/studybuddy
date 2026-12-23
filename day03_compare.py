
import time
from studybuddy.llm import get_llm

models = {
    "Groq Large - GPT OSS 120B": get_llm(
        provider="groq",
        model="openai/gpt-oss-120b"
    ),

    "Groq Small - GPT OSS 20B": get_llm(
        provider="groq",
        model="openai/gpt-oss-20b"
    )
}

prompts = [
    "What is Generative AI? Explain in simple words.",

    "What is the difference between a chatbot and "
    "an AI agent? Give one example.",

    "Explain how an LLM predicts the next token "
    "using a simple example."
]

for name, model in models.items():

    print("\n" + "=" * 50)
    print("MODEL:", name)
    print("=" * 50)

    for i, prompt in enumerate(prompts, 1):

        start = time.perf_counter()

        response = model.invoke(prompt)

        elapsed = time.perf_counter() - start

        print(f"\nPROMPT {i}: {prompt}")
        print(f"TIME: {elapsed:.2f} seconds")
        print("ANSWER:")
        print(response.content)
