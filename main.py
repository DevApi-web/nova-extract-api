from fastapi import FastAPI
from app.api.analyze import router as analyze_router

app = FastAPI(
    title="NovaAPI - Website Intelligence API",
    description="Professional Website Intelligence API",
    version="1.0.0"
)

app.include_router(analyze_router)

@app.get("/")
def home():
    return {
        "message": "Welcome to NovaAPI 🚀",
        "status": "Running"
    }