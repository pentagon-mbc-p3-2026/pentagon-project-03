"""Minimal HTTP liveness endpoint; no data or external-service checks."""

from typing import Literal

from fastapi import FastAPI
from pydantic import BaseModel


class HealthResponse(BaseModel):
    status: Literal["ok"]


app = FastAPI(title="PENTAGON Backend", docs_url="/docs", openapi_url="/openapi.json", redoc_url=None)


@app.get("/health", response_model=HealthResponse)
def health() -> HealthResponse:
    """Report only that this application can handle an HTTP request."""
    return HealthResponse(status="ok")
