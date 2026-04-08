from fastapi import FastAPI, Request, Depends
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import Session
from .routes import router, get_db
from . import models
from .database import Base, engine

app = FastAPI()

# Configure templates
templates = Jinja2Templates(directory="app/templates")

@app.get("/")
def read_root(request: Request):
    return templates.TemplateResponse(request=request, name="index.html") 

@app.get("/dashboard")
def dashboard(request: Request, db: Session = Depends(get_db)):
    items = db.query(models.Item).all()
    return templates.TemplateResponse(request=request, name="dashboard.html") 

@app.get("/login")
def login_page(request: Request):
    return templates.TemplateResponse(request=request, name="login.html")

@app.get('/health')
def health_check():
    return {"healthy": True}

app.include_router(router, prefix="/api/v1")