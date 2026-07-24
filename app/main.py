from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.v1.tickets import router as ticket_router
from app.api.v1.ai import router as ai_router
from app.core.config import settings
from app.core.database import engine
from app.models.ticket_model import Base
from fastapi import Request
from fastapi.responses import JSONResponse
from app.middleware.response_time import response_time_middleware
from app.core.exceptions import TicketNotFoundError
from fastapi import HTTPException
from app.core.database import AsyncSessionLocal
from sqlalchemy import text
@asynccontextmanager
async def lifespan(app: FastAPI): 
    yield

app=FastAPI(title="Ticket API",Lifespan=lifespan)


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.API_VERSION,
    debug=settings.DEBUG,
    lifespan=lifespan,
)
app.middleware("http")(response_time_middleware)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
@app.exception_handler(TicketNotFoundError)
async def ticket_not_found_handler(
    request: Request,
    exc: TicketNotFoundError
):
    return JSONResponse(
        status_code=404,
        content={
            "detail": "Ticket not found"
        },
    )
@app.get("/ready")
async def ready():
    return {
        "status": "ready"
    }
 
@app.get("/health")
async def health():
    try:
        async with AsyncSessionLocal() as db:
            await db.execute(text("SELECT 1"))
        return {
            "status": "healthy"
        }
    except Exception:
        raise HTTPException(
            status_code=503,
            detail="Database unavailable",
        )
 
app.include_router(ticket_router)
app.include_router(ai_router)

@app.get("/")
async def root():
    return {
        "message": "Ticket Management API is running"
    }

