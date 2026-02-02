from fastapi import FastAPI
from src.app.api.user import router

app = FastAPI()

app.include_router(router)