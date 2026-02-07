from fastapi import APIRouter
from app.api.endpoints import auth, files, links, audit

api_router = APIRouter()
api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
api_router.include_router(files.router, prefix="/files", tags=["files"])
api_router.include_router(links.router, prefix="/links", tags=["links"])
api_router.include_router(audit.router, prefix="/audit", tags=["audit"])
from app.api.endpoints import mfa
api_router.include_router(mfa.router, prefix="/mfa", tags=["mfa"])


