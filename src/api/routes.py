import os
import shutil
from fastapi import APIRouter, UploadFile, File
from fastapi.responses import FileResponse
from src.agents.content_extractor import ContentExtractor
from src.agents.summarizer import Summarizer
from src.agents.slide_generator import SlideGenerator
from llama_index.llms.groq import Groq
from dotenv import load_dotenv

load_dotenv()  # load GROQ_API_KEY from .env

router = APIRouter()

UPLOAD_DIR = "uploads/"
OUTPUT_DIR = "output/"
os.makedirs(UPLOAD_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)

GENERATED_PPTX = os.path.join(OUTPUT_DIR, "generated_presentation.pptx")


@router.post("/upload/")
async def upload_file(file: UploadFile = File(...)):
    """Upload a file for processing."""
    file_path = os.path.join(UPLOAD_DIR, file.filename)
    with open(file_path, "wb") as f:
        shutil.copyfileobj(file.file, f)
    return {"filename": file.filename, "message": "File uploaded successfully."}


@router.post("/generate/")
async def generate_presentation():
    """Extract text, summarize, and generate PPT."""
    extractor = ContentExtractor(directory=UPLOAD_DIR)
    extracted_content = extractor.extract_from_directory()
    full_text = "\n".join(extracted_content.values())

    # Initialize LLM
    GROQ_API_KEY = os.getenv("GROQ_API_KEY")
    if not GROQ_API_KEY:
        return {"error": "GROQ_API_KEY not set in environment."}

    llm = Groq(model="llama3-70b-8192", api_key=GROQ_API_KEY)
    summarizer = Summarizer(llm=llm)

    summary_text = summarizer.summarize(full_text)

    # Convert summary string to list of bullets
    # Assumes summary is numbered: "1. ... 2. ... 3. ..."
    bullets = [line.strip() for line in summary_text.split("\n") if line.strip()]

    # Generate PPT
    slide_generator = SlideGenerator(output_path=OUTPUT_DIR)
    slide_generator.create_slide_deck("Generated Presentation", bullets)

    return {"message": "Presentation generated successfully.", "pptx_path": GENERATED_PPTX}


@router.get("/download/")
async def download_presentation():
    """Download the latest generated PPT."""
    if not os.path.exists(GENERATED_PPTX):
        return {"error": "No presentation found. Please generate first."}

    return FileResponse(
        path=GENERATED_PPTX,
        filename="generated_presentation.pptx",
        media_type="application/vnd.openxmlformats-officedocument.presentationml.presentation"
    )
