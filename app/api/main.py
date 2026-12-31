import logging
from typing import Literal

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from app.db import engine

logger = logging.getLogger(__name__)

app = FastAPI(title="Super App API", version="0.1.0")


class Status(BaseModel):
    status: Literal["ok"]


class Error(BaseModel):
    detail: str


@app.get("/health", operation_id="getHealth", tags=["system"])
def get_health() -> Status:
    return Status(status="ok")


@app.get(
    "/health/ready",
    operation_id="getReadiness",
    tags=["system"],
    responses={503: {"model": Error}},
)
def get_readiness() -> Status:
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
    except SQLAlchemyError as exc:
        logger.exception("Database is not reachable")
        raise HTTPException(503, "Database is not reachable") from exc
    return Status(status="ok")
