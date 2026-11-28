from fastapi import FastAPI, Depends 
from todo_model import todo_model
from config import SessionLocal, engine, session
import database_model

database_model.Base.metadata.create_all(bind = engine)

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Create a todo
@app.post("/home")
def create_Todo(todo : todo_model, db : session = Depends(get_db)):
    new_todo = database_model.todo(title = todo.title, completed = todo.completed)
    db.add(new_todo)
    db.commit()
    db.refresh(new_todo)
    return {
        "message" : "created successfully",
        "data"    : new_todo
    }