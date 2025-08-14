from fastapi import APIRouter

from app.service import OpenAIServiceDep

router = APIRouter()

@router.post('/ask')
async def ask(question: str, openai_service: OpenAIServiceDep) -> list[str]:
    answers = openai_service.ask(question)
    return answers
    