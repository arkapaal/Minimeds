from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings

# These will only load when first request comes in
_embedding = None
_db = None

def get_db():
    global _embedding, _db
    if _db is None:
        _embedding = HuggingFaceEmbeddings(
            model_name="BAAI/bge-small-en-v1.5"
        )
        _db = FAISS.load_local(
            "faiss_index",
            _embedding,
            allow_dangerous_deserialization=True
        )
    return _db

def retrieve_context(query):
    db = get_db()
    docs = db.similarity_search(query, k=3)
    context = "\n".join([doc.page_content for doc in docs])
    return context