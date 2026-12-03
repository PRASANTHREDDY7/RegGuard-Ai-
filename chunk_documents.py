from read_documents import read_all_documents
from langchain_text_splitters import RecursiveCharacterTextSplitter
def make_chunks(pages):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=200,
        chunk_overlap=40,
        length_function=lambda text: len(text.split())
    )
    chunks = splitter.split_documents(pages)
    return chunks
if __name__ == "__main__":
    pages = read_all_documents()
    chunks = make_chunks(pages)
    print("Total pages:", len(pages))
    print("Total chunks:", len(chunks))
    if chunks:
        print(chunks[0].page_content)
        print(chunks[0].metadata)