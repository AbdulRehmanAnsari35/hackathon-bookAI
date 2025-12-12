from fastapi import APIRouter
from ..services.textbook_service import TextbookService
from ..models.textbook import Textbook

router = APIRouter()
textbook_service = TextbookService()

@router.post("/textbooks")
def generate_textbook(topic: str):
    return textbook_service.generate_textbook(topic)

@router.put("/textbooks/{textbook_id}")
def update_textbook(textbook_id: int, textbook: Textbook):
    return textbook_service.update_textbook(textbook_id, textbook)

@router.get("/textbooks")
def get_textbooks():
    return []
