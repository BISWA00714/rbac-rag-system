import os
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings

DATA_PATH = "document/"

def load_documents():
    docs = []
    for dept in ["finance", "legal", "hr"]:
        folder = os.path.join(DATA_PATH, dept)
        if not os.path.isdir(folder):
            print(f"Skipping missing folder: {folder}")
            continue
        for file in os.listdir(folder):
            if not file.endswith(".txt"):
                continue
            filepath = os.path.join(folder, file)
            loader = TextLoader(filepath, encoding="utf-8")
            data = loader.load()

            # Add metadata
            for d in data:
                d.metadata["department"] = dept

            docs.extend(data)
            print(f" Loaded {dept}/{file}")
    return docs

def create_vectorstore():
    print("\n═══ Ingesting Documents ═══\n")
    docs = load_documents()

    if not docs:
        print(" No documents found. Check the 'document/' folder.")
        return

    print(f"\n  → {len(docs)} documents loaded. Chunking …")
    splitter = RecursiveCharacterTextSplitter(chunk_size=300, chunk_overlap=50)
    chunks = splitter.split_documents(docs)
    print(f"  → {len(chunks)} chunks created. Embedding …")

    embeddings = HuggingFaceEmbeddings()
    db = FAISS.from_documents(chunks, embeddings)

    db.save_local("vectorstore")
    print(f"\n  ✓ Vector store saved with {len(chunks)} chunks.")
    print("\n═══ Ingestion Complete ═══\n")

if __name__ == "__main__":
    create_vectorstore()