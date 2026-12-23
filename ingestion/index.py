from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_qdrant import QdrantVectorStore
from qdrant_client import QdrantClient, models
from qdrant_client.http.models import Distance, VectorParams, SparseVectorParams
from app.core.config import get_settings
from ingestion.load import load_pdfs_as_markdown
from ingestion.chunk import chunk_documents
from langchain_qdrant import FastEmbedSparse, QdrantVectorStore, RetrievalMode


def build_index():
    settings = get_settings()


    docs = load_pdfs_as_markdown("data/gale.pdf")
    chunks = chunk_documents(docs)

    sparse_embeddings = FastEmbedSparse(model_name="Qdrant/bm25")


    embeddings = GoogleGenerativeAIEmbeddings(
        model=settings.embedding_model,
        google_api_key=settings.gemini_api_key,
    )

    client = QdrantClient(path="tmp/qdrant_collection")

    collections = [c.name for c in client.get_collections().collections]
    if settings.qdrant_collection not in collections:
        client.create_collection(
            collection_name=settings.qdrant_collection,
            vectors_config={"dense": VectorParams(
                size=3072,
                distance=Distance.COSINE,
            )},
            sparse_vectors_config={"sparse": SparseVectorParams(index=models.SparseIndexParams(on_disk=False))}
        )

    vectorstore = QdrantVectorStore(
        client=client,
        collection_name=settings.qdrant_collection,
        embedding=embeddings,
        sparse_embedding=sparse_embeddings,
        retrieval_mode=RetrievalMode.HYBRID,
        vector_name="dense",
        sparse_vector_name="sparse"
    )

    vectorstore.add_documents(chunks)
    print("Indexing complete")
    return vectorstore

if __name__ == "__main__":
    build_index()