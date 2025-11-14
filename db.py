from sqlalchemy import create_engine, Column, Integer, String, DateTime, Boolean, Text
from sqlalchemy.orm import declarative_base, sessionmaker
from datetime import datetime
from config import DB_URL

engine = create_engine(DB_URL, echo=False, future=True)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
Base = declarative_base()

class Post(Base):
    __tablename__ = "posts"

    id = Column(Integer, primary_key=True, index=True)
    platform = Column(String, index=True)          # "instagram", "x", etc.
    content = Column(Text)                         # caption / text
    media_type = Column(String, default="text")    # "image", "video", "text"
    media_path = Column(String, nullable=True)     # local file path if any
    status = Column(String, default="planned")     # "planned", "posted", "failed"
    scheduled_at = Column(DateTime)
    posted_at = Column(DateTime, nullable=True)
    error_message = Column(Text, nullable=True)

def init_db():
    Base.metadata.create_all(bind=engine)
