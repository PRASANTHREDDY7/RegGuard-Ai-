
from pathlib import Path
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from search import retriever
import config

llm = ChatOllama(
    model=config.LLM_MODEL,
    temperature=0,
    reasoning=False,
)

prompt = ChatPromptTemplate.from_template("""
You are a compliance assistant.
Answer using only the given context.
Cite the source number after each fact, like [1].
If the answer is not available, say "I could not find this in the documents."

Context:
{context}

Question: {question}
""")

chain = prompt | llm | StrOutputParser()

question = "When must a company report a serious hack?"

docs = retriever.invoke(question)

context = "\n\n".join(
    f"[{i}] {Path(doc.metadata['source']).stem}, page {doc.metadata.get('page', 0) + 1}\n{doc.page_content}"
    for i, doc in enumerate(docs, start=1)
)

answer = chain.invoke({"context": context, "question": question})

print("Question:", question)
print("\nAnswer:\n" + answer)
print("\nSources:")
for i, doc in enumerate(docs, start=1):
    print(f"[{i}] {Path(doc.metadata['source']).stem}, page {doc.metadata.get('page', 0) + 1}")