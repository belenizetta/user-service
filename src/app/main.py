from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from .api.router import router as api_router
from .config import get_settings
import logging
import json


class JsonFormatter(logging.Formatter):
    def format(self, record: logging.LogRecord) -> str:
        payload = {
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
            "time": self.formatTime(record, datefmt="%Y-%m-%dT%H:%M:%S"),
        }
        return json.dumps(payload, ensure_ascii=False)


def configure_logging():
    handler = logging.StreamHandler()
    handler.setFormatter(JsonFormatter())
    root = logging.getLogger()
    root.handlers = []
    root.addHandler(handler)
    root.setLevel(logging.INFO)


settings = get_settings()
configure_logging()

app = FastAPI(
    title="user-service",
    version="1.0.0",
    description="Servicio de usuarios con CRUD completo",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_router, prefix="")


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}

# Move the stock validation logic to a private or service function
def validate_stock(order):
    # Add your stock validation logic here
    pass

@app.post("/orders")
def create_order(order: dict, settings: Settings = Depends(get_settings)):
    # Validate stock before creating the order
    validate_stock(order)
    
    # Existing logic to create the order
    # ...
    return {"message": "Order created successfully"}