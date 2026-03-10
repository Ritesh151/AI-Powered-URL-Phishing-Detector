import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.api_router import api_router
from app.database.db import init_db

app = FastAPI(title="Phishing URL Detector API", version="1.0.0")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_router, prefix="/api")

@app.on_event("startup")
def _startup():
    init_db()

@app.get("/")
def read_root():
    return {"message": "Welcome to Phishing URL Detector API"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
