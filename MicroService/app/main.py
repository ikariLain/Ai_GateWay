from fastapi import FastAPI
from app.routers.AiRouter import router as AiRouter

app = FastAPI(
  title="AI Learning API",
  version="1.0.0",
)

app.include_router(AiRouter, prefix="/ai", tags=["AI"])

@app.get("/")
def root():
    return {"message": "FastApi is running"}