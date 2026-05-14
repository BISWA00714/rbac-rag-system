from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from rbac import has_access

def get_filtered_docs(query, role, user_id=None):
    embeddings = HuggingFaceEmbeddings()
    db = FAISS.load_local("vectorstore", embeddings, allow_dangerous_deserialization=True)

    docs = db.similarity_search(query, k=5)

    filtered = []

    for doc in docs:
        dept = doc.metadata["department"]
        content = doc.page_content

        if has_access(role, dept, content, user_id):
            filtered.append(doc)

    return filtered