
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_qdrant import QdrantVectorStore

import config
from read_documents import read_all_documents
from chunk_documents import make_chunks

embeddings = HuggingFaceEmbeddings(
    model_name=config.EMBEDDING_MODEL,
    model_kwargs={"device": "mps"},
    encode_kwargs={"normalize_embeddings": True},
)

chunks = make_chunks(read_all_documents())
print("Chunks to save:", len(chunks))

QdrantVectorStore.from_documents(
    chunks,
    embeddings,
    path=str(config.QDRANT_FOLDER),
    collection_name="regguard",
    force_recreate=True,
)

print("Saved to Qdrant!")