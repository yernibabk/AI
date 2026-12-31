
from database import Base
from sqlalchemy import Integer, String, Boolean, Column

class Todos(Base):
    __tablename__ = 'todo'
    id = Column(Integer, index = True, primary_key = True)
    titile = Column(String)
    description = Column(String)
    priority = Column(Integer)
    complete = Column(Boolean, default = False)

