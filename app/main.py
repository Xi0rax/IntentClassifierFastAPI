from contextlib import asynccontextmanager

import torch
import uvicorn
from fastapi import FastAPI
from loguru import logger
from transformers import (
    DistilBertTokenizerFast,
    DistilBertForSequenceClassification
)

from app.config import MODEL_PATH, DEVICE
from app.routes import intent, uptime


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info(f"Loading model from {MODEL_PATH}")

    tokenizer = DistilBertTokenizerFast.from_pretrained(MODEL_PATH)
    model = DistilBertForSequenceClassification.from_pretrained(MODEL_PATH)

    model.to(DEVICE)
    model.eval()

    app.state.tokenizer = tokenizer
    app.state.model = model

    logger.success("Model loaded successfully")
    yield

    logger.info("Application terminated")


app = FastAPI(
    lifespan=lifespan,
    title="Intent Classification API"
)

app.include_router(intent.router, tags=["Intent API"])
app.include_router(uptime.router, tags=["Uptime API"])

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=2221,
        log_level="info",
        workers=1
    )
