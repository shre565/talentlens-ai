import os
import chromadb
from chromadb.config import Settings
from sentence_transformers import SentenceTransformer

# Use a lightweight model for embeddings
_model = None
_chroma_client = None

def get_model():
    global _model
    if _model is None:
        _model = SentenceTransformer('all-MiniLM-L6-v2')
    return _model

def get_chroma_client():
    global _chroma_client
    if _chroma_client is None:
        persist_dir = os.path.join(os.path.dirname(__file__), '..', 'chroma_db')
        os.makedirs(persist_dir, exist_ok=True)
        _chroma_client = chromadb.PersistentClient(path=persist_dir)
    return _chroma_client

def get_collections():
    client = get_chroma_client()
    profiles_col = client.get_or_create_collection("profiles")
    resumes_col = client.get_or_create_collection("resumes")
    return profiles_col, resumes_col

def embed_text(text):
    model = get_model()
    return model.encode(text).tolist()

def semantic_search(query_text, collection_name="profiles", top_k=5):
    """Search profiles by semantic similarity."""
    try:
        client = get_chroma_client()
        collection = client.get_or_create_collection(collection_name)
        query_embedding = embed_text(query_text)
        results = collection.query(
            query_embeddings=[query_embedding],
            n_results=top_k
        )
        return results
    except Exception as e:
        print(f"Semantic search error: {e}")
        return {"ids": [[]], "distances": [[]], "metadatas": [[]]}

def add_to_collection(doc_id, text, metadata, collection_name="profiles"):
    """Add a document to vector collection."""
    try:
        client = get_chroma_client()
        collection = client.get_or_create_collection(collection_name)
        embedding = embed_text(text)
        collection.upsert(
            ids=[str(doc_id)],
            embeddings=[embedding],
            metadatas=[metadata],
            documents=[text]
        )
        return True
    except Exception as e:
        print(f"Add to collection error: {e}")
        return False

