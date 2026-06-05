FROM python:3.11
WORKDIR /app
COPY . .
RUN pip install fastapi python-dotenv sqlalchemy psycopg2-binary \
    python-multipart \
    llama-index llama-index-vector-stores-chroma llama-index-embeddings-ollama \
    llama-index-llms-groq llama-index-readers-file chromadb groq
CMD ["uvicorn","api.main:app","--host","0.0.0.0","--port","8002"]