from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
import os
import logging
from dotenv import load_dotenv
import google.generativeai as genai

# Load environment variables from .env file
load_dotenv()

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="Gemini Text Translator",
    version="1.0.0",
    description="A FastAPI-based text translation service powered by Google Gemini LLM"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class TranslateRequest(BaseModel):
    """Request model for text translation"""
    text: str = Field(..., min_length=1, max_length=10000, description="Text to translate")
    source_lang: str | None = Field(None, description="Source language (e.g., English, optional)")
    target_lang: str = Field(..., min_length=1, description="Target language (e.g., Spanish, French, Hindi)")

class TranslateResponse(BaseModel):
    """Response model for translation"""
    translated_text: str
    original_text: str
    source_language: str | None
    target_language: str
    model: str

class HealthResponse(BaseModel):
    """Health check response"""
    status: str
    model: str
    version: str

MODEL_NAME = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

@app.on_event("startup")
def configure_gemini() -> None:
    """Configure Gemini API on application startup"""
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        logger.error("GEMINI_API_KEY is not set")
        raise RuntimeError("GEMINI_API_KEY environment variable is not set")
    try:
        genai.configure(api_key=api_key)
        logger.info(f"Gemini API configured successfully with model: {MODEL_NAME}")
    except Exception as exc:
        logger.error(f"Failed to configure Gemini API: {exc}")
        raise RuntimeError(f"Failed to configure Gemini API: {exc}")

@app.get("/health", response_model=HealthResponse)
def health():
    """Health check endpoint"""
    return {
        "status": "ok",
        "model": MODEL_NAME,
        "version": "1.0.0"
    }

@app.post("/translate", response_model=TranslateResponse)
def translate(req: TranslateRequest):
    """Translate text using Google Gemini LLM
    
    Args:
        req: TranslateRequest containing text, optional source language, and target language
        
    Returns:
        TranslateResponse with translated text and metadata
        
    Raises:
        HTTPException: If translation fails
    """
    try:
        logger.info(f"Translation request received. Target: {req.target_lang}")
        model = genai.GenerativeModel(MODEL_NAME)
        source = f" from {req.source_lang}" if req.source_lang else " preserving the original meaning"
        prompt = (
            "You are a professional translator with expertise in multiple languages. "
            f"Translate the following text{source} to {req.target_lang}. "
            "Return ONLY the translated text without any explanations, comments, or additional text.\n\n"
            f"Text to translate: {req.text}"
        )
        response = model.generate_content([prompt])
        translated = (response.text or "").strip()
        if not translated:
            logger.warning("Empty translation returned from Gemini API")
            raise ValueError("Empty translation returned from API")
        logger.info(f"Translation completed successfully")
        return TranslateResponse(
            translated_text=translated,
            original_text=req.text,
            source_language=req.source_lang,
            target_language=req.target_lang,
            model=MODEL_NAME
        )
    except ValueError as ve:
        logger.error(f"Validation error: {ve}")
        raise HTTPException(status_code=400, detail=f"Validation failed: {ve}")
    except Exception as exc:
        logger.error(f"Translation failed: {exc}")
        raise HTTPException(status_code=500, detail=f"Translation failed: {str(exc)}")

@app.get("/")
def root():
    """Root endpoint with API info"""
    return {
        "message": "Welcome to Gemini Text Translator API",
        "version": "1.0.0",
        "endpoints": {
            "health": "/health",
            "translate": "/translate",
            "docs": "/docs"
        }
    }
