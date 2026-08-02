from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    Boolean,
    ForeignKey
)
from sqlalchemy.orm import DeclarativeBase, relationship

class Base(DeclarativeBase):
    pass
    
    
class Student(Base):
    __tablename__ = "students"
    
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    level = Column(String, nullable=False)
    current_lesson = Column(Integer)
    notes = relationship("StudentNote", back_populates="student")
    
class Lesson(Base):
    __tablename__ = "lessons"
    
    id = Column(Integer, primary_key=True)
    level = Column(String, nullable=False)
    number = Column(Integer, nullable=False)
    title = Column(String)
    items = relationship("LessonItem", back_populates="lesson")
    
class LessonItem(Base):
    __tablename_="leeson_items"
    
    id= Column(Integer, primary_key=True)
    lesson_id = Column(Integer, ForeignKey("lessons.id"))
    type = Column(String)
    #grammar
    #vocabulary
    #conversation
    #homework
    #game
    #little_word
    #reading
    #listening
    title = Column(String)
    content = Column(Text)
    order = Column(Integer)
    lesson = relationship("Lesson", back_populates="items")
    
class StudentNote(Base):
    __tablename__ = "student_notes"
    
    id = Column(Integer, primary_key=True)
    student_id = Column(Integer, ForeignKey("students.id"))
    lesson = Column(Integer)
    text = Column(Text)
    student = relationship("Student", back_populates="notes")
    
class StudentExtraItem(Base):
    __tablename__ = "student_extra_items"
    
    id = Column(Integer, primary_key=True)
    student_id = Column(Integer)
    word = Column(String)
    #vocabulary
    #grammar
    title = Column(String)
    content = Column(Text)
    
class StudentFlag(Base):
    __tablename__ = "student_flags"
    
    id = Column(Integer, primary_key=True)
    student_id = Column(Integer)
    item_type = Column(String)
    title = Column(String)
    note = Column(Text)
    resolved = Column(Boolean, default=False)

    
    
































