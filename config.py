
import os
from pathlib import Path
from dotenv import load_dotenv

PROJECT_FOLDER = Path(__file__).parent
load_dotenv(PROJECT_FOLDER / ".env")

# Folders
SEC_FOLDER = PROJECT_FOLDER / "data" / "sec"
POLICY_FOLDER = PROJECT_FOLDER / "data" / "policies"
QDRANT_FOLDER = PROJECT_FOLDER / "data" / "qdrant_db"

# Models
EMBEDDING_MODEL = "BAAI/bge-small-en-v1.5"                       # local, free
RERANKER_MODEL = "BAAI/bge-reranker-base"                        # local, free
LLM_MODEL = os.getenv("LLM_MODEL", "qwen3:8b")                   # local LLM (Ollama)
OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434")   # where Ollama runs

# Identity for sec.gov
SEC_USER_AGENT = os.getenv("SEC_USER_AGENT", "")