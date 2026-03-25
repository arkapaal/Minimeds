from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from ai.ingestion.document_loader import load_documents

VECTOR_PATH = "faiss_index"

def create_embeddings():

    docs = load_documents()

    embeddings = HuggingFaceEmbeddings(
        model_name="BAAI/bge-small-en-v1.5"
    )

    db = FAISS.from_texts(docs, embeddings)

    db.save_local(VECTOR_PATH)

    print("Vector DB created")

if __name__ == "__main__":
    create_embeddings()