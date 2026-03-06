from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from sqlalchemy.orm import Session
DATABASE_URL = "sqlite:///./linkforge.db"

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})

SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)

Base = declarative_base()
# This allows FastAPI to inject database sessions.
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()