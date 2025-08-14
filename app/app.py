import os
from contextlib import asynccontextmanager

from fastapi import FastAPI
from dotenv import load_dotenv

from app.database  import ChromaDBRepo
from app.router import router


@asynccontextmanager
async def lifespan(app: FastAPI):
    if os.getenv("INIT_DB") == "1":
        ChromaDBRepo().init_db()
    yield

def create_app():
    load_dotenv()

    app = FastAPI(lifespan=lifespan)
    app.include_router(router)

    return app