from fastapi import FastAPI
from starlette.middleware.cors import CORSMiddleware
from starlette.responses import JSONResponse
from exceptions.handlers import register_exception_handlers
from api import register_routers
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from gateways.retry import RetryBudget

import httpx
from config import settings


def get_app() -> FastAPI:
    app = FastAPI(
        docs_url='/docs',
        openapi_url='/openapi.json',
        default_response_class=JSONResponse,
        lifespan=lifespan,
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=['*'],
        allow_credentials=True,
        allow_methods=['*'],
        allow_headers=['*'],
    )
    register_exception_handlers(app)
    register_routers(app)
    return app

@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    app.state.invoice_client = httpx.AsyncClient(
        base_url=settings.invoicing_service_url,
        timeout=httpx.Timeout(connect=1.0, read=2.0, write=3.0, pool=1.0),
        limits=httpx.Limits(
            max_connections=20,
            max_keepalive_connections=10,
            keepalive_expiry=30.0,
        ),
    )
    app.state.retry_budget = RetryBudget()
    yield
    await app.state.invoice_client.aclose()