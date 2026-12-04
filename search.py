
from pathlib import Path
import torch
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_qdrant import QdrantVectorStore
import config

# Apple GPU on a Mac, normal CPU everywhere else (like inside Docker)
DEVICE = "mps" if torch.backends.mps.is_available() else "cpu"

embeddings = HuggingFaceEmbeddings(
    model_name=config.EMBEDDING_MODEL,
    model_kwargs={"device": DEVICE},
    encode_kwargs={"normalize_embeddings": True},
)

store = QdrantVectorStore.from_existing_collection(
    embedding=embeddings,
    path=str(config.QDRANT_FOLDER),
    collection_name="regguard",
)

retriever = store.as_retriever(
    search_type="similarity",
    search_kwargs={"k": 5},
)


if __name__ == "__main__":
    question = "When must a company report a serious hack?"
    results = retriever.invoke(question)

    print("Question:", question, "\n")
    for doc in results:
        source = Path(doc.metadata["source"]).stem
        page = doc.metadata.get("page", 0) + 1
        print(f"Source: {source} | Page: {page}")
        print(doc.page_content[:200])
        print()