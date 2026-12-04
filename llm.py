# llm.py
# The LLM for the whole project: local Qwen3 through Ollama.

from langchain_ollama import ChatOllama
import config


def get_llm():
    return ChatOllama(
        model=config.LLM_MODEL,
        base_url=config.OLLAMA_URL,   # localhost on the Mac, the ollama container in Docker
        temperature=0,
        reasoning=False,
    )