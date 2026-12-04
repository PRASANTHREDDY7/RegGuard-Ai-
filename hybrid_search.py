# hybrid_search.py
# Keyword search (BM25) + vector search, merged into one result list.

import re
from langchain_community.retrievers import BM25Retriever
from langchain_classic.retrievers import EnsembleRetriever

from read_documents import read_all_documents
from chunk_documents import make_chunks
from search import retriever

chunks = make_chunks(read_all_documents())

# Keyword search: only words and numbers, lowercase ("risks?" -> "risks")
bm25 = BM25Retriever.from_documents(
    chunks,
    k=5,
    preprocess_func=lambda text: re.findall(r"\w+", text.lower()),
)

# Hybrid search: merge keyword + vector results
hybrid_retriever = EnsembleRetriever(
    retrievers=[bm25, retriever],
    weights=[0.5, 0.5],
)


if __name__ == "__main__":
    question = "What did the 2011 SEC staff guidance say about disclosing cybersecurity risks?"
    docs = hybrid_retriever.invoke(question)
    for doc in docs[:5]:
        print(doc.metadata["source"].split("/")[-1])