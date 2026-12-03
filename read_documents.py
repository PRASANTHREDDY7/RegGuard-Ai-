from langchain_community.document_loaders import PyMuPDFLoader,BSHTMLLoader,TextLoader
import config
def read_all_documents():
    pages = []
    for path in config.SEC_FOLDER.iterdir():
        if path.suffix == ".pdf":
            loader = PyMuPDFLoader(str(path))
        elif path.suffix == ".htm":
            loader = BSHTMLLoader(str(path))
        else:
            continue
        pages.extend(loader.load())
    for path in config.POLICY_FOLDER.glob("*.txt"):
        loader = TextLoader(str(path), encoding="utf-8")
        pages.extend(loader.load())
    return pages
if __name__ == "__main__":
    pages = read_all_documents()
    print("Total pages:", len(pages))
    example = pages[-1]
    print("Metadata:", example.metadata)
    print(example.page_content[:400])