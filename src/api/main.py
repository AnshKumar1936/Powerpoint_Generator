from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.api.routes import router

# Create FastAPI app
app = FastAPI(
    title="PowerPoint File Generator API",
    description="API for uploading, summarizing, and generating PowerPoint presentations using Groq + FastAPI",
    version="1.0.0"
)

# Enable CORS (allow frontend access)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # you can restrict to specific frontend later
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Root endpoint
@app.get("/")
async def root():
    return {"message": "Welcome to the PowerPoint File Generator API!"}

# Register routes from routes.py
app.include_router(router, prefix="/api")
