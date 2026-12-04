import os
from pathlib import Path
from dotenv import load_dotenv
PROJECT_FOLDER = Path(__file__).parent
load_dotenv(PROJECT_FOLDER / ".env")
SEC_FOLDER = PROJECT_FOLDER / "data" / "sec"           
POLICY_FOLDER = PROJECT_FOLDER / "data" / "policies"    
EMBEDDING_MODEL = "BAAI/bge-small-en-v1.5"      
LLM_MODEL = os.getenv("LLM_MODEL", "qwen3:8b") 
SEC_USER_AGENT = os.getenv("SEC_USER_AGENT", "")
QDRANT_FOLDER = PROJECT_FOLDER / "data" / "qdrant_db"
RERANKER_MODEL = "BAAI/bge-reranker-base"