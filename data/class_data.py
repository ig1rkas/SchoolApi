from sqlalchemy import create_engine, Column, Integer, String, Text, Boolean, DateTime, ForeignKey
from sqlalchemy.orm import declarative_base, relationship, sessionmaker
from datetime import datetime

from .db_session import SqlAlchemyBase


class Class(SqlAlchemyBase):
    __tablename__ = 'class'

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(length=20), unique=True, nullable=False)
    teacher_id = Column(Integer, ForeignKey("teacher.id"), nullable=False)
    
    teacher = relationship("Teacher", back_populates="classes") 
    students = relationship("Student", back_populates="class_data")  