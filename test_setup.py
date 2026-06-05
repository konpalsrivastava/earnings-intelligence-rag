from dotenv import load_dotenv
import os
load_dotenv()

# verify key loaded
api_key = os.getenv("GROQ_API_KEY")
print("Key loaded:", api_key is not None)

from groq import Groq as GroqClient

print("Testing LLM...")
client = GroqClient(api_key=api_key)
chat_completion = client.chat.completions.create(messages=[{"role": "user", "content": "Say hello in one sentence"}],model="llama-3.1-8b-instant",)
print("LLM works:", chat_completion.choices[0].message.content)

print("\nTesting embeddings...")
from llama_index.embeddings.ollama import OllamaEmbedding
embed_model = OllamaEmbedding(model_name="nomic-embed-text")
embedding = embed_model.get_text_embedding("test sentence")
print("Embedding works, length:", len(embedding))

print("\nTesting ChromaDB...")
import chromadb
client_db = chromadb.Client()
collection = client_db.create_collection("test")
print("ChromaDB works:", collection.name)

print("\nAll setup complete!")