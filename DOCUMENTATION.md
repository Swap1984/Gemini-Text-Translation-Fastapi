# Gemini Translation API - Complete Documentation

## Table of Contents
1. [Overview](#overview)
2. [Features](#features)
3. [System Requirements](#system-requirements)
4. [Installation](#installation)
5. [Configuration](#configuration)
6. [Running the Application](#running-the-application)
7. [API Reference](#api-reference)
8. [Usage Examples](#usage-examples)
9. [Error Handling](#error-handling)
10. [Production Deployment](#production-deployment)

---

## Overview
The **Gemini Translation API** is a production-ready FastAPI-based text translation service powered by Google's Gemini LLM. It provides a REST API for translating text between various languages with high accuracy and minimal latency.

**Technology Stack:**
- Backend: Python 3.10+ with FastAPI
- LLM: Google Gemini 1.5 Flash
- API Server: Uvicorn
- Data Validation: Pydantic

---

## Features
✅ **Multi-language Translation** - Support for 100+ languages  
✅ **Professional Quality** - Uses Gemini LLM for accurate translations  
✅ **REST API** - Simple HTTP-based interface with JSON payloads  
✅ **CORS Support** - Cross-origin request handling for frontend integration  
✅ **Error Handling** - Comprehensive error messages and logging  
✅ **Health Checks** - Built-in endpoint for monitoring service health  
✅ **Request Validation** - Pydantic models for input/output contracts  
✅ **Interactive Documentation** - Swagger UI at `/docs`  

---

## System Requirements
- **Python**: 3.10 or higher
- **OS**: Windows, macOS, or Linux
- **RAM**: Minimum 2GB (4GB recommended)
- **Internet**: Required for Gemini API communication
- **Google Cloud API Key**: Valid Gemini API credentials

---

## Installation

### Step 1: Clone or Create Project Directory
```bash
cd Text_Translation_Gemini_FastAPI
```

### Step 2: Create Virtual Environment
```bash
# Windows
python -m venv venv
.\venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Verify Installation
```bash
pip list
```

You should see: `fastapi`, `uvicorn`, `google-generativeai`, `pydantic`, etc.

---

## Configuration

### Environment Variables
Create a `.env` file in the project root (or set system environment variables):

```bash
# Required
GEMINI_API_KEY=your_api_key_here

# Optional (defaults to gemini-2.5-flash)
GEMINI_MODEL=gemini-2.5-flash
```

### Obtaining Gemini API Key
1. Visit [Google AI Studio](https://aistudio.google.com/app/apikey)
2. Click "Create API Key"
3. Select or create a project
4. Copy the generated API key
5. Set it as `GEMINI_API_KEY` environment variable

### Setting Environment Variables

**Windows (PowerShell):**
```powershell
$env:GEMINI_API_KEY = "your_api_key_here"
$env:GEMINI_MODEL = "gemini-2.5-flash"
```

**Windows (CMD):**
```cmd
set GEMINI_API_KEY=your_api_key_here
set GEMINI_MODEL=gemini-2.5-flash
```

**macOS/Linux:**
```bash
export GEMINI_API_KEY="your_api_key_here"
export GEMINI_MODEL="gemini-2.5-flash"
```

---

## Running the Application

### Development Mode
```bash
uvicorn app:app --reload --host 0.0.0.0 --port 8000
```

**Output:**
```
INFO:     Uvicorn running on http://0.0.0.0:8000
INFO:     Application startup complete
```

### Production Mode
```bash
uvicorn app:app --host 0.0.0.0 --port 8000 --workers 4
```

### Access the API
- **Base URL**: `http://localhost:8000`
- **Documentation**: `http://localhost:8000/docs` (Swagger UI)
- **Alternative Docs**: `http://localhost:8000/redoc` (ReDoc)

---

## API Reference

### 1. Health Check Endpoint

**Endpoint:** `GET /health`

**Purpose:** Verify API is running and Gemini is configured

**Response:**
```json
{
  "status": "ok",
  "model": "gemini-2.5-flash",
  "version": "1.0.0"
}
```

**cURL:**
```bash
curl http://localhost:8000/health
```

---

### 2. Root Information Endpoint

**Endpoint:** `GET /`

**Purpose:** Get API information and available endpoints

**Response:**
```json
{
  "message": "Welcome to Gemini Text Translator API",
  "version": "1.0.0",
  "endpoints": {
    "health": "/health",
    "translate": "/translate",
    "docs": "/docs"
  }
}
```

---

### 3. Translation Endpoint

**Endpoint:** `POST /translate`

**Description:** Translate text from one language to another

**Request Body:**
```json
{
  "text": "Hello, how are you?",
  "source_lang": "English",
  "target_lang": "Spanish"
}
```

**Parameters:**
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| text | string | Yes | Text to translate (1-10,000 characters) |
| source_lang | string | No | Source language (e.g., "English", "French") |
| target_lang | string | Yes | Target language (e.g., "Spanish", "Hindi") |

**Success Response (200):**
```json
{
  "translated_text": "Hola, ¿cómo estás?",
  "original_text": "Hello, how are you?",
  "source_language": "English",
  "target_language": "Spanish",
  "model": "gemini-2.5-flash"
}
```

**Error Response (500):**
```json
{
  "detail": "Translation failed: [error details]"
}
```

**cURL Example:**
```bash
curl -X POST http://localhost:8000/translate \
  -H "Content-Type: application/json" \
  -d {
    "text": "Hello, how are you?",
    "source_lang": "English",
    "target_lang": "Spanish"
  }
```

---

## Usage Examples

### Example 1: Translate English to Spanish
**Request:**
```bash
curl -X POST http://localhost:8000/translate \
  -H "Content-Type: application/json" \
  -d {
    "text": "The quick brown fox jumps over the lazy dog",
    "source_lang": "English",
    "target_lang": "Spanish"
  }
```

**Response:**
```json
{
  "translated_text": "El rápido zorro marrón salta sobre el perro perezoso",
  "original_text": "The quick brown fox jumps over the lazy dog",
  "source_language": "English",
  "target_language": "Spanish",
  "model": "gemini-2.5-flash"
}
```

### Example 2: Translate Without Source Language
**Request:**
```bash
curl -X POST http://localhost:8000/translate \
  -H "Content-Type: application/json" \
  -d {
    "text": "Bonjour, comment allez-vous?",
    "target_lang": "German"
  }
```

**Response:**
```json
{
  "translated_text": "Hallo, wie geht es Ihnen?",
  "original_text": "Bonjour, comment allez-vous?",
  "source_language": null,
  "target_language": "German",
  "model": "gemini-2.5-flash"
}
```

### Example 3: Python Client Example
```python
import requests

API_URL = "http://localhost:8000/translate"

payload = {
    "text": "Machine learning is fascinating",
    "source_lang": "English",
    "target_lang": "Hindi"
}

response = requests.post(API_URL, json=payload)
data = response.json()

print(f"Original: {data['original_text']}")
print(f"Translated: {data['translated_text']}")
print(f"Target Language: {data['target_language']}")
```

---

## Error Handling

### Error Response Format
All errors follow this standard format:
```json
{
  "detail": "Error description"
}
```

### Common Error Codes

| Status Code | Error | Cause | Solution |
|-------------|-------|-------|----------|
| 400 | Validation Error | Invalid request format | Check JSON structure and field types |
| 422 | Unprocessable Entity | Missing required fields | Include all required fields |
| 500 | Translation Failed | API error or invalid input | Check GEMINI_API_KEY, ensure valid language names |
| 503 | Service Unavailable | Gemini API down | Retry after waiting |

### Debugging Tips
1. **Check Logs:** Review application logs for detailed error messages
2. **Validate Input:** Ensure `text` length is between 1-10,000 characters
3. **Test Health:** Call `/health` endpoint to verify service status
4. **Verify API Key:** Ensure `GEMINI_API_KEY` environment variable is set correctly

---

## Production Deployment

### Best Practices
1. **Security:**
   - Never commit API keys to version control
   - Use environment variables or secrets management
   - Enable HTTPS/TLS in production

2. **Performance:**
   - Use multiple workers: `--workers 4`
   - Implement caching for repeated translations
   - Add rate limiting middleware

3. **Monitoring:**
   - Enable structured logging
   - Set up error tracking
   - Monitor API response times

4. **Scaling:**
   - Use a production ASGI server (Gunicorn with Uvicorn workers)
   - Implement load balancing
   - Consider containerization (Docker)

### Docker Deployment
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY app.py .
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
```

### Docker Run
```bash
docker build -t gemini-translator .
docker run -e GEMINI_API_KEY=your_key -p 8000:8000 gemini-translator
```

---

## Troubleshooting

### Issue: "GEMINI_API_KEY is not set"
**Solution:** Set the environment variable before running the app
```bash
# Windows PowerShell
$env:GEMINI_API_KEY = "your_key_here"

# Linux/macOS
export GEMINI_API_KEY="your_key_here"
```

### Issue: "Empty translation returned from API"
**Solution:** Ensure your API key has Generative AI access

### Issue: Slow Response Times
**Solution:** Gemini LLM requires time for inference; expect 1-3 seconds per request

---

## Support & Contact
For issues or questions:
1. Check the [Google Gemini Documentation](https://ai.google.dev/)
2. Review application logs for detailed errors
3. Verify API quotas in Google Cloud Console

---

**Version:** 1.0.0  
**Last Updated:** February 2026
