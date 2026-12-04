
from langchain_community.cross_encoders import HuggingFaceCrossEncoder
from langchain_classic.retrievers.document_compressors import CrossEncoderReranker
from langchain_classic.retrievers import ContextualCompressionRetriever

import config
from search import retriever as vector_retriever
from hybrid_search import bm25, hybrid_retriever

bm25.k = 15
vector_retriever.search_kwargs = {"k": 15}

# Step 2: the re-ranker reads question + chunk together and scores them
reranker_model = HuggingFaceCrossEncoder(
    model_name=config.RERANKER_MODEL,
    model_kwargs={"device": "mps"},
)
reranker = CrossEncoderReranker(model=reranker_model, top_n=5)   # keep the best 5

# Put it together: hybrid search -> re-ranker
rerank_retriever = ContextualCompressionRetriever(
    base_retriever=hybrid_retriever,
    base_compressor=reranker,
)


if __name__ == "__main__":
    question = "When must a company report a serious hack?"
    for doc in rerank_retriever.invoke(question):
        print(doc.metadata["source"].split("/")[-1], "| page", doc.metadata.get("page", 0) + 1)