from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import os
import sys
from api.database import SessionLocal, QueryLog
import json
from dotenv import load_dotenv
from fastapi import UploadFile, File
import shutil

load_dotenv()
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
from rag.retriever import query_index , load_index
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)

#input schema
class Question(BaseModel):
    question:str

# load index once when API starts
base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
index = load_index(base_dir)
 
@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    # Save the uploaded file
    file_path = os.path.join(base_dir, "data", "transcripts", file.filename)
    with open(file_path, "wb") as f:
        shutil.copyfileobj(file.file, f)

    from ingestion.pdf_loader import load_pdfs
    from ingestion.chunker import build_index

    transcripts_path=os.path.join(base_dir,"data","transcripts")
    docs=load_pdfs(transcripts_path)
    build_index(docs,base_dir)

    return {"message": f"{file.filename} uploaded and indexed successfully"}

@app.post("/query")
def answer_question(q:Question):
    #querying the index:
    ans = query_index(index,q.question)
    #format sources
    sources = []
    for node in ans.source_nodes:
        sources.append({
            "file": node.metadata.get("file_name", "unknown"),
            "score": round(node.score, 2),
            "snippet": node.text[:200]
        })

    # save to PostgreSQL
    try:
        db = SessionLocal()
        avg_score = round(sum([n.score for n in ans.source_nodes]) / len(ans.source_nodes), 2)
        log = QueryLog(
           question  = q.question,
           answer    = ans.response,
           sources   = json.dumps([s["file"] for s in sources]),
           avg_score = avg_score
        )
        db.add(log)
        db.commit()
        db.close()
    except Exception as e:
        print(f"DB error: {e}")
    #return answer and sources
    return {"answer": ans.response, "sources": sources}