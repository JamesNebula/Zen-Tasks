from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"status": "online", "message": "Zen SaaS is alive"}

@app.get('/health')
def health_check():
    return {"healthy": True}