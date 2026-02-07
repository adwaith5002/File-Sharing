from fastapi import APIRouter, Request, Depends
from fastapi.templating import Jinja2Templates
from app.api import deps
from app import models

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")

@router.get("/login")
def login_page(request: Request):
    return templates.TemplateResponse("login.html", {"request": request, "title": "Login"})

@router.get("/register")
def register_page(request: Request):
    return templates.TemplateResponse("register.html", {"request": request, "title": "Register"})

@router.get("/upload")
def upload_page(request: Request):
    return templates.TemplateResponse("upload.html", {"request": request, "title": "Upload"})

@router.get("/download/{token}")
def download_page(request: Request, token: str):
    return templates.TemplateResponse("download.html", {"request": request, "title": "Download", "token": token})

@router.get("/dashboard")
def dashboard_page(request: Request):
    # We can inject user context via dependency if using cookies, but here using localStorage mostly.
    # But verify token logic is client side for MVP templates.
    # Ideally should be server-side rendered with cookie auth.
    # For now, minimal.
    return templates.TemplateResponse("dashboard.html", {"request": request, "title": "Dashboard"})

@router.get("/")
def home_page(request: Request):
    return templates.TemplateResponse("login.html", {"request": request, "title": "SecureShare"}) # Redirect to login usually
