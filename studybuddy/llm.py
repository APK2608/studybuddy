
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()


def get_llm(temperature=0.3, provider=None, model=None):

    provider = (
        provider or os.getenv("LLM_PROVIDER", "groq")
    ).lower()

    if provider == "groq":

        api_key = os.getenv("GROQ_API_KEY")

        if not api_key:
            raise ValueError("GROQ_API_KEY is missing")

        model_name = model or os.getenv(
            "GROQ_MODEL",
            "openai/gpt-oss-120b"
        )

        return ChatGroq(
            model=model_name,
            temperature=temperature,
            api_key=api_key
        )

    elif provider == "ollama":

        # Import only when Ollama is requested
        from langchain_ollama import ChatOllama

        model_name = model or os.getenv(
            "OLLAMA_MODEL", "llama3.2"
        )

        return ChatOllama(
            model=model_name,
            temperature=temperature
        )

    else:
        raise ValueError(
            "Provider must be groq or ollama"
        )