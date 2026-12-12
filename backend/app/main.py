from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes.database import router as database_router
from app.api.routes.sql import router as sql_router

app = FastAPI(
    title="QueryCraft AI",
    description="AI-powered Natural Language to SQL Platform",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(database_router, prefix="/api")
app.include_router(sql_router, prefix="/api")


@app.get("/")
async def root():
    return {
        "message": "Welcome to QueryCraft AI",
        "status": "Running",
        "version": "1.0.0",
    }


@app.get("/health")
async def health():
    return {
        "status": "healthy",
        "service": "QueryCraft AI Backend",
        "version": "1.0.0",
    }
