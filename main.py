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

@app.get("/list")
def get_Todo(db : session = Depends(get_db)):
    todo_list = db.query(database_model.todo).all()
    return {
        "length" : len(todo_list),
        "data"    : todo_list
     }

@app.get("/list/{todo_id}")
def get_Id(todo_id : int, db : session = Depends(get_db)):
    new_todo = db.query(database_model.todo).filter(database_model.todo.todo_id == todo_id).first()
    return {
            "message" : "fetched successfully",
            "data"    : new_todo
        }

@app.put("/edit/{todo_id}")
def update_todo(todo_id : int,title : str, completed : bool,db : session = Depends(get_db)):
    new_todo = db.query(database_model.todo).filter(database_model.todo.todo_id == todo_id).first()
    new_todo.title = title
    new_todo.completed = completed
    db.commit()
    db.refresh(new_todo)
    return{
        "message" : "updated successfully",
        "data"    : new_todo
    }

@app.delete("/edit/{todo_id}")
def delete_todo(todo_id : int,db : session = Depends(get_db)):
    todo_rem = db.query(database_model.todo).filter(database_model.todo.todo_id == todo_id).first()
    db.delete(todo_rem)
    db.commit()
    db.refresh(todo_rem)
    return{
            "message" : "deleted successfully",
            "data"    : todo_rem
        }