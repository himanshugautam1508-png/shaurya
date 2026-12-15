import logging

from fastapi import FastAPI
from pydantic import BaseModel, Field

from app import __version__
from app.config import settings

logging.basicConfig(
    level=settings.log_level,
    format="%(asctime)s %(levelname)s %(name)s %(message)s",
)
logger = logging.getLogger(settings.app_name)

app = FastAPI(title=settings.app_name, version=__version__)


class EchoRequest(BaseModel):
    message: str = Field(min_length=1, max_length=1000)


class EchoResponse(BaseModel):
    message: str
    length: int


@app.get("/health")
def health() -> dict:
    """Liveness/readiness probe for load balancers and orchestrators."""
    return {"status": "ok", "version": __version__, "env": settings.environment}


@app.post("/echo", response_model=EchoResponse)
def echo(payload: EchoRequest) -> EchoResponse:
    """Example endpoint: replace with your real business logic."""
    logger.info("echo called, length=%d", len(payload.message))
    return EchoResponse(message=payload.message, length=len(payload.message))
