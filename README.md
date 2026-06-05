# 📊 Earnings Intelligence

Most RAG projects I came across were simple chatbot wrappers around LLM APIs. I wanted to understand how modern AI systems actually work under the hood, so I built a complete Retrieval-Augmented Generation (RAG) pipeline for financial document analysis.

The system allows users to upload earnings call transcripts and financial reports, index them into a vector database, and ask natural language questions over the documents.

## Why I Built This

Financial documents often contain hundreds of pages of information spread across earnings calls, annual reports, and investor presentations.

Finding specific information manually is time-consuming. I wanted to build a system that could retrieve relevant information semantically and generate grounded answers instead of relying on generic LLM responses.

## Architecture

```text
PDF Upload      -> Financial reports and earnings call transcripts
PDF Reader      -> Extracts text from uploaded documents
Chunking        -> Splits documents into retrieval-friendly sections
Ollama          -> Generates embeddings using nomic-embed-text
ChromaDB        -> Stores vector embeddings for semantic search
LlamaIndex      -> Retrieval pipeline
Groq Llama 3.1 -> Generates grounded answers from retrieved context
FastAPI         -> Handles ingestion and query APIs
PostgreSQL      -> Stores query history and retrieval metadata
Next.js         -> Interactive frontend for document upload and Q&A
Docker          -> Runs the entire system with one command
```

## Tech Stack

| Layer               | Technology                               |
| ------------------- | ---------------------------------------- |
| Frontend            | Next.js, React, TypeScript, Tailwind CSS |
| Backend             | FastAPI, Python                          |
| Retrieval Framework | LlamaIndex                               |
| Embeddings          | Ollama, nomic-embed-text                 |
| LLM                 | Groq, Llama 3.1 8B Instant               |
| Vector Database     | ChromaDB                                 |
| Database            | PostgreSQL, SQLAlchemy                   |
| Deployment          | Docker, Docker Compose                   |

## Key Features

* Upload and analyze financial PDFs
* Generate embeddings locally using Ollama
* Store vectors in ChromaDB for semantic retrieval
* Ask natural language questions over uploaded documents
* Generate source-backed answers using Groq-hosted Llama 3.1
* Log user queries and retrieval scores in PostgreSQL
* Fully containerized deployment using Docker Compose

## What Makes This Different

* **End-to-end RAG pipeline** — not just an LLM API wrapper
* **Local embedding generation** using Ollama
* **Persistent vector storage** with ChromaDB
* **Source-aware retrieval** using LlamaIndex
* **Production-style architecture** with FastAPI, PostgreSQL, Docker, and a separate frontend

## Retrieval Pipeline

| Stage                | Purpose                                                |
| -------------------- | ------------------------------------------------------ |
| PDF Parsing          | Extract text from uploaded documents                   |
| Chunking             | Split large documents into retrieval-friendly sections |
| Embedding Generation | Convert text into vector representations               |
| Vector Search        | Retrieve semantically relevant chunks                  |
| LLM Generation       | Generate answers using retrieved context               |
| Query Logging        | Store questions, answers, and retrieval metrics        |

## Example Query

### Question

```text
What was the revenue guidance for FY26?
```

### Answer

```text
The revenue guidance for FY26 is 1% to 3% in constant currency terms.
```

### Retrieved Sources

```text
infosys_q1_fy26_earningscall.pdf
earningscall.pdf
```

## Project Structure

```text
earnings-rag/
├── api/
│   ├── main.py
│   └── database.py
├── ingestion/
│   ├── pdf_loader.py
│   └── chunker.py
├── rag/
│   └── retriever.py
├── frontend/
│   └── app/
├── data/
│   ├── transcripts/
│   ├── chroma_db/
│   └── index_storage/
├── docker-compose.yml
└── README.md
```

## How to Run

```bash
git clone <repo-url>
cd earnings-rag
docker-compose up --build
```

Then open:

* Frontend: http://localhost:3000
* Backend: http://localhost:8002

## What I Learned

* How Retrieval-Augmented Generation works internally
* Vector embeddings and semantic search
* Building document ingestion pipelines
* Using ChromaDB as a persistent vector database
* Integrating Groq-hosted LLMs into applications
* Docker networking and container communication
* Designing full-stack AI applications

## Challenges

The hardest part was integrating Ollama inside a Dockerized environment.

Containers cannot communicate using `localhost`; they communicate through service names defined in `docker-compose.yml`. Debugging container networking, model availability, and embedding generation failures helped me understand how production AI systems are deployed.

Another challenge was building a reliable ingestion pipeline that could process PDFs, generate embeddings, and persist vectors without breaking retrieval quality.

## Future Improvements

* Hybrid search (semantic + keyword)
* Retrieval reranking
* Source snippet highlighting
* Multi-document collections
* User authentication
* Evaluation metrics for retrieval quality

## Author

Konpal Srivastava
B.Tech CSE, KIIT University (Expected 2027)

LinkedIn: https://linkedin.com/in/konpal-srivastava
GitHub: https://github.com/konpalsrivastava
