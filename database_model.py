from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import Column,String,Boolean,Integer

Base = declarative_base()
class todo(Base):
    todo_id = Column(Integer, primary_key = True, index = True)
    title = Column(String)
    completed = Column(Boolean, default=False)

