
# studybuddy/llm.py

import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

# Load environment variables
load_dotenv()


def get_llm(temperature=0.3):

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError(
            "GROQ_API_KEY not found. Check your .env file."
        )

    llm = ChatGroq(
        model="qwen/qwen3.8-27b",
        temperature=temperature,
        api_key=api_key
    )

    return llm