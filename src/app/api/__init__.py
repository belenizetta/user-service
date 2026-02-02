from fastapi import FastAPI
from src.app.api.v1 import router

app = FastAPI()

app.include_router(router)