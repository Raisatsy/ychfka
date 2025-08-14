import os
import logging
from typing import Annotated

from fastapi import Depends
from openai import OpenAI

from app.database import ChromaDBRepo, ChromaDBRepoDep

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class OpenAIService:
    def __init__(self, repo: ChromaDBRepo):
        self.client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))
        self.repo = repo

    def ask(self, question: str) -> list[str]:
        context_docs = self._get_context_docs(question)
        logger.info(f"Ask openai {question} with contex: {context_docs}")
        response = self.client.chat.completions.create(
            model="gpt-5-mini",
            messages=[
                {"role": "system", "content": context_docs},
                {"role": "user", "content": question}


            ]
        )
        answer = [choice.message.content for choice in response.choices]
        return answer



    def _get_context_docs(self, question: str, n_results: int = 5) -> str:
        texts = self.repo.search(query_texts=[question], n_results=n_results)
        return "\n\n".join(texts)





def get_openai_service(repo: ChromaDBRepoDep) -> OpenAIService:
    return OpenAIService(repo=repo)

OpenAIServiceDep = Annotated[OpenAIService, Depends(get_openai_service)]