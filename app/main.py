from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from app.core.config import settings
from app.api import api_router
from app.db.session import engine
from app.db.base_class import Base
from app.api.endpoints import web

# Create tables if not exist (Fallback for failed migrations)
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title=settings.PROJECT_NAME,
    openapi_url=f"{settings.API_V1_STR}/openapi.json"
)

# Mount static files (if we decide to serve them simply for MVP)
# app.mount("/static", StaticFiles(directory="static"), name="static")

app.include_router(web.router, tags=["web"])
app.include_router(api_router, prefix=settings.API_V1_STR)

