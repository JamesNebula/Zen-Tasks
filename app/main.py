from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from .routes import router
from .database import Base, engine

app = FastAPI()

# Configure templates
templates = Jinja2Templates(directory="app/templates")

@app.get("/")
def read_root(request: Request):
    return templates.TemplateResponse("index.html", {"request": request}) # type: ignore

@app.get("/dashboard")
def dashboard(request: Request):
    return templates.TemplateResponse("dashboard.html", {"request": request})

@app.get('/health')
def health_check():
    return {"healthy": True}

app.include_router(router, prefix="/api/v1")