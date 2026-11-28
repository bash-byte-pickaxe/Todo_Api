from pydantic import BaseModel

class todo_model(BaseModel):
    todo_id : int
    title : str
    completed : bool = False