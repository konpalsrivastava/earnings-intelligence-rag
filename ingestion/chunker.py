def build_index(documents,base_dir):
    chroma_path = os.path.join(base_dir, "data", "chroma_db")
    index_path = os.path.join(base_dir, "data", "index_storage")
 #setting up the embedding model
    from llama_index.embeddings.ollama import OllamaEmbedding
    embed_model = OllamaEmbedding(model_name="nomic-embed-text",base_url="http://ollama:11434")

  #setting up chromaDB storage
    import chromadb
    from llama_index.vector_stores.chroma import ChromaVectorStore
    chroma_client = chromadb.PersistentClient(path=chroma_path)
    chroma_collection = chroma_client.get_or_create_collection("earnings")
    vector_store = ChromaVectorStore(chroma_collection=chroma_collection)

  #create index from documents
    from llama_index.core import StorageContext,VectorStoreIndex
    from llama_index.core.node_parser import SentenceSplitter

    splitter = SentenceSplitter(chunk_size=512, chunk_overlap=50)
    storage_context = StorageContext.from_defaults(vector_store=vector_store)
    index = VectorStoreIndex.from_documents(documents,storage_context=storage_context,transformations=[splitter],embed_model=embed_model,show_progress=True)
  
  #saving the index
    index.storage_context.persist(persist_dir=index_path)

    print("Index built and saved successfully")
    print(f"ChromaDB saved to: {chroma_path}")
    print(f"Index saved to: {index_path}")
    return index
import os
if __name__ == "__main__":
    from pdf_loader import load_pdfs

    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    transcripts_path = os.path.join(base_dir, "data", "transcripts")

    print("Loading PDFs...")
    documents = load_pdfs(transcripts_path)

    print("Building index...")
    index = build_index(documents,base_dir)
    print("Done!")
