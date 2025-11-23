from sqlalchemy import Column, Integer, String, Boolean
from sqlalchemy.orm import relationship
from src.conf.base import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, index=True)
    email = Column(String, unique=True, index=True)
    password = Column(String)
    avatar = Column(String, nullable=True)
    confirmed = Column(Boolean, default=False)
    contacts = relationship("Contact", back_populates="owner")
