from fastapi import FastAPI, Depends
from todo_model import todo_model
from config import SessionLocal, engine
import database_model

database_model.Base.metadata.create_all(bind = engine)

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()



    