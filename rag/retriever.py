import os
import chromadb
from llama_index.core import VectorStoreIndex, Settings
from llama_index.embeddings.ollama import OllamaEmbedding
from llama_index.vector_stores.chroma import ChromaVectorStore
from llama_index.llms.groq import Groq
from dotenv import load_dotenv
import sys

current_dir = os.path.dirname(os.path.abspath(__file__))
ingestion_path = os.path.join(os.path.dirname(current_dir),"ingestion")
sys.path.append(ingestion_path)

from pdf_loader import load_pdfs

load_dotenv()

def load_index(base_dir):
    """
    Load saved index from ChromaDB.
    """
    # Step 1 define paths
    chroma_path = chroma_path = os.path.join(base_dir, "data", "chroma_db")

    # Step 2 set up embedding model
    embed_model = embed_model = OllamaEmbedding(model_name="nomic-embed-text",base_url="http://ollama:11434")

    # Step 3 set up LLM
    llm = Groq(model="llama-3.1-8b-instant",api_key=os.getenv("GROQ_API_KEY"))

    # Step 4  configure settings
    Settings.embed_model = embed_model
    Settings.llm = llm

    # Step 5 - load ChromaDB
    chroma_client = chromadb.PersistentClient(path=chroma_path)
    chroma_collection = chroma_client.get_or_create_collection("earnings")
    vector_store = ChromaVectorStore(chroma_collection=chroma_collection)

    # Step 6 - load index from vector store
    index = VectorStoreIndex.from_vector_store(vector_store)
    print("Index loaded successfully")
    return index


def query_index(index, question):
    """
    Query the index with a question and return answer with citations.
    """
    # Step 1 - create query engine
    query_engine = index.as_query_engine(similarity_top_k=5)

    # Step 2 - query
    response = query_engine.query(question)

    return response

#test block
if __name__ == "__main__":
    #from pdf_loader import load_pdfs

    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    index = load_index(base_dir)
    ans = query_index(index,"What are the key risks mentioned?")
    print("Answer:", ans)
    print("\nSources:")
    for node in ans.source_nodes:
        print(f"→ {node.metadata.get('file_name', 'unknown')} "
          f"(score: {round(node.score, 2)})")