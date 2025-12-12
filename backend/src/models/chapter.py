from sqlalchemy import Column, Integer, String, ForeignKey, Text
from sqlalchemy.orm import relationship
from .textbook import Base

class Chapter(Base):
    __tablename__ = "chapters"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    content = Column(Text)
    textbook_id = Column(Integer, ForeignKey("textbooks.id"))
    textbook = relationship("Textbook", back_populates="chapters")
