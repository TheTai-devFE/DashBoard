from fastapi import FastAPI
from contextlib import asynccontextmanager
from .Database.db import init_db


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup code here
    print("Starting up...")
    await init_db()
    yield
    print("Shutting down...")


app = FastAPI(lifespan=lifespan)
