from sqlalchemy import Column, Integer, String, Enum
from app.database import Base


enum_status = ["pendente", "verificado", "cancelado"]

class Guest(Base):
    __tablename__ = "guests"
    
    id = Column(Integer, primary_key=True, autoincmrent=True)
    name = Column(String, nullable=True)
    codigo = Column(String, nullable=True)
    status = Column(Enum(*enum_status), nullable=True, default="pendente")