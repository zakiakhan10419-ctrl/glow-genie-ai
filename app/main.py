"""Glow Genie AI backend application entry point."""

import logging
from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager

from fastapi import FastAPI
from sqlalchemy import text

from app.core.config import settings
from app.database.session import engine

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
        logger.info("Database configuration loaded successfully.")
    except Exception:
        logger.exception("Failed to initialize the database engine.")
        raise
    yield


app = FastAPI(title=settings.APP_NAME, lifespan=lifespan)
