# Gemini Text Translation API

A production-ready REST API for translating text using Google's Gemini LLM, built with FastAPI.

## Quick Start

### Prerequisites
- Python 3.10+
- Google Gemini API Key ([Get one here](https://aistudio.google.com/app/apikey))

### Installation
```bash
# Create virtual environment
python -m venv venv

# Activate it
# Windows:
.\venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Configuration
```bash
# Set environment variables
# Windows (PowerShell):
$env:GEMINI_API_KEY = "your_api_key_here"

# Windows (CMD):
set GEMINI_API_KEY=your_api_key_here

# macOS/Linux:
export GEMINI_API_KEY="your_api_key_here"
```

### Run the Server
```bash
uvicorn app:app --reload
```

Server will be available at: `http://localhost:8000`

### Test the API
```bash
curl -X POST http://localhost:8000/translate \
  -H "Content-Type: application/json" \
  -d '{
    "text": "Hello, how are you?",
    "source_lang": "English",
    "target_lang": "Spanish"
  }'
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | API information |
| GET | `/health` | Health check |
| POST | `/translate` | Translate text |
| GET | `/docs` | Swagger UI documentation |

## Project Structure
```
Text_Translation_Gemini_FastAPI/
|- app.py                 # FastAPI application
|- requirements.txt       # Python dependencies
|- README.md              # This file
|- DOCUMENTATION.md       # Detailed documentation
`- ARCHITECTURE.md        # Technical architecture
```

## Features

- Multi-language translation support (100+ languages)
- Production-ready error handling
- CORS support for cross-origin requests
- Comprehensive logging
- Request validation with Pydantic
- Interactive Swagger UI documentation
- Health check endpoint
- Environment-based configuration

## Documentation

- **[Full Documentation](DOCUMENTATION.md)** - Complete setup, configuration, and API reference
- **[Technical Architecture](ARCHITECTURE.md)** - System design and data flow diagrams

## Environment Variables

| Variable | Required | Default | Description |
|----------|----------|---------|-------------|
| `GEMINI_API_KEY` | Yes | N/A | Google Gemini API Key |
| `GEMINI_MODEL` | No | `gemini-2.5-flash` | Model to use |

## Example Request

```python
import requests

response = requests.post(
    "http://localhost:8000/translate",
    json={
        "text": "The weather is beautiful today",
        "source_lang": "English",
        "target_lang": "French"
    }
)

print(response.json())
# Output:
# {
#   "translated_text": "Le temps est magnifique aujourd'hui",
#   "original_text": "The weather is beautiful today",
#   "source_language": "English",
#   "target_language": "French",
#   "model": "gemini-2.5-flash"
# }
```

## Deployment

### Using Docker
```bash
docker build -t gemini-translator .
docker run -e GEMINI_API_KEY=your_key \
           -p 8000:8000 \
           gemini-translator
```

### Production Server
```bash
uvicorn app:app --host 0.0.0.0 --port 8000 --workers 4
```

## Troubleshooting

**Issue:** "GEMINI_API_KEY is not set"
- Solution: Ensure API key is set in environment variables

**Issue:** Slow responses
- Solution: Gemini LLM inference typically takes 1-3 seconds per request

**Issue:** Empty translation
- Solution: Verify API key has Generative AI access permissions

## License

This project is part of an assignment for Text Translation using Gemini LLM and FastAPI.

## Support

For detailed information, refer to:
1. [Complete Documentation](DOCUMENTATION.md)
2. [Architecture Diagram](ARCHITECTURE.md)
3. [Google Gemini Documentation](https://ai.google.dev/)

## Screenshots

Screenshots for the running server and sample requests are saved in the `screenshots/` folder. Preview them below (replace filenames if yours differ):

- **Swagger UI (docs):** ![Swagger UI](screenshots/Fastapi_page.png)
- **Swagger UI (bottom):** ![Swagger UI bottom](screenshots/Fastapi_page_bottom.png)
- **Translate request:** ![Translate request](screenshots/Input_request_english.png)
- **Translate response:** ![Translate response](screenshots/Response_Hindi.png)

---

**Created:** February 2026  
**Version:** 1.0.0
