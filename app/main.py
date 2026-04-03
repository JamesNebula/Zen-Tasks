from fastapi import FastAPI
from .routes import router
from .database import Base, engine

#create tables
Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get("/")
def read_root():
    return {"status": "online", "message": "Zen SaaS is alive"}

@app.get('/health')
def health_check():
    return {"healthy": True}

app.include_router(router, prefix="/api/v1")