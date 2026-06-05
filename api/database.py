from sqlalchemy import create_engine, Column, String, Float, DateTime ,Integer
from sqlalchemy.orm import declarative_base
from sqlalchemy.orm import sessionmaker
import datetime
import json

import os
from dotenv import load_dotenv
load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://postgres:Konpal19%40@localhost:5432/earnings_rag")

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()

class QueryLog(Base):
    __tablename__ = "queries"

    id         = Column(Integer, primary_key=True,autoincrement=True)
    question   = Column(String)
    answer     = Column(String)
    sources    = Column(String)
    avg_score  = Column(Float)
    timestamp  = Column(DateTime, default=datetime.datetime.utcnow)

Base.metadata.create_all(engine)