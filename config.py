from sqlalchemy.orm import sessionmaker, session
from sqlalchemy import create_engine

db_url = "postgresql://postgres:Howl@localhost:5432/Todo"
engine = create_engine(db_url)
SessionLocal = sessionmaker(autoflush=False,bind = engine)