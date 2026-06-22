import chromadb
from chromadb.config import Settings
import os

# Connect to ChromaDB (locally via SQLite or via Docker)
CHROMA_HOST = os.getenv("CHROMA_HOST", "localhost")
CHROMA_PORT = os.getenv("CHROMA_PORT", "8000")

# For local development without Docker, use persistent client
persist_directory = "./chroma_db"
if os.path.exists(persist_directory) or not os.getenv("CHROMA_HOST"):
    client = chromadb.PersistentClient(path=persist_directory)
else:
    client = chromadb.HttpClient(host=CHROMA_HOST, port=CHROMA_PORT, settings=Settings(allow_reset=True))

def get_or_create_collection(collection_name: str):
    return client.get_or_create_collection(name=collection_name)

class VectorMemory:
    def __init__(self, collection_name: str = "jarvis_memory"):
        self.collection = get_or_create_collection(collection_name)

    def add_memory(self, user_id: str, text: str, metadata: dict = None):
        if metadata is None:
            metadata = {}
        metadata["user_id"] = user_id
        
        # Simple ID generation for now
        import uuid
        doc_id = str(uuid.uuid4())
        
        self.collection.add(
            documents=[text],
            metadatas=[metadata],
            ids=[doc_id]
        )
        return doc_id

    def query_memory(self, user_id: str, query: str, n_results: int = 5):
        results = self.collection.query(
            query_texts=[query],
            n_results=n_results,
            where={"user_id": user_id}
        )
        return results
