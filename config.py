
import os
from pathlib import Path
from dotenv import load_dotenv
PROJECT_FOLDER = Path(__file__).parent
load_dotenv(PROJECT_FOLDER / ".env")

SEC_FOLDER = PROJECT_FOLDER / "data" / "sec"
POLICY_FOLDER = PROJECT_FOLDER / "data" / "policies"
QDRANT_FOLDER = PROJECT_FOLDER / "data" / "qdrant_db"

EMBEDDING_MODEL = "BAAI/bge-small-en-v1.5"                    # local, free
RERANKER_MODEL = "BAAI/bge-reranker-base"                     # local, free
LLM_MODEL = os.getenv("LLM_MODEL", "qwen3:8b")                # local LLM (Ollama)

SEC_USER_AGENT = os.getenv("SEC_USER_AGENT", "")

