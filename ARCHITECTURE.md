# Technical Architecture - Gemini Translation API

## System Overview

The Gemini Translation API is a modern, scalable REST API built with FastAPI and powered by Google's Gemini LLM. The architecture follows a layered approach with clear separation of concerns.

---

## Architecture Diagram

### High-Level System Architecture

```
┌─────────────────────────────────────────────────────────────────────┐
│                         CLIENT LAYER                                │
│  (Web Browser, Desktop App, Mobile App, CLI Tools)                  │
└────────────────────┬────────────────────────────────────────────────┘
                     │
                     │ HTTP/HTTPS
                     │ REST API Calls
                     │
┌────────────────────▼────────────────────────────────────────────────┐
│                      API SERVER LAYER (Uvicorn)                     │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  ┌──────────────────────────────────────────────────────────────┐  │
│  │            FastAPI Application (app.py)                      │  │
│  ├──────────────────────────────────────────────────────────────┤  │
│  │                                                              │  │
│  │  ┌─────────────────────────────────────────────────────┐   │  │
│  │  │  Route Handlers & Request Processing                │   │  │
│  │  │  - GET  /health          (Health Check)            │   │  │
│  │  │  - GET  /                (API Info)                │   │  │
│  │  │  - POST /translate       (Main Translation Logic)   │   │  │
│  │  └─────────────────────────────────────────────────────┘   │  │
│  │                          │                                   │  │
│  │  ┌─────────────────────────────────────────────────────┐   │  │
│  │  │          Pydantic Models (Validation)               │   │  │
│  │  │  - TranslateRequest (input validation)             │   │  │
│  │  │  - TranslateResponse (output format)               │   │  │
│  │  │  - HealthResponse                                  │   │  │
│  │  └─────────────────────────────────────────────────────┘   │  │
│  │                          │                                   │  │
│  │  ┌─────────────────────────────────────────────────────┐   │  │
│  │  │     Middleware & Utilities                           │   │  │
│  │  │  - CORS Middleware (Cross-Origin Support)           │   │  │
│  │  │  - Logging & Error Handling                         │   │  │
│  │  │  - Configuration Management                         │   │  │
│  │  └─────────────────────────────────────────────────────┘   │  │
│  │                                                              │  │
│  └──────────────────────────────────────────────────────────────┘  │
│                                                                     │
└────────────────────┬────────────────────────────────────────────────┘
                     │
                     │ HTTPS
                     │ genai.generate_content()
                     │
┌────────────────────▼────────────────────────────────────────────────┐
│                    EXTERNAL AI SERVICE LAYER                        │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  ┌──────────────────────────────────────────────────────────────┐  │
│  │         Google Generative AI API                             │  │
│  │  - Model: gemini-2.5-flash                                   │  │
│  │  - Endpoint: https://generativeai.googleapis.com            │  │
│  │  - Authentication: API Key (GEMINI_API_KEY)                 │  │
│  │  - Response: Translated text from LLM                        │  │
│  └──────────────────────────────────────────────────────────────┘  │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
```

---

## Data Flow Diagram

```
┌──────────────────┐
│  Client Request  │
│  (JSON Payload)  │
└────────┬─────────┘
         │
         ▼
┌────────────────────────────────────┐
│  HTTP POST /translate              │
│  {                                 │
│    "text": "...",                  │
│    "source_lang": "...",           │
│    "target_lang": "..."            │
│  }                                 │
└────────┬─────────────────────────────┘
         │
         ▼
┌────────────────────────────────────┐
│  Request Validation (Pydantic)     │
│  - Check required fields           │
│  - Validate text length            │
│  - Sanitize inputs                 │
└────────┬─────────────────────────────┘
         │
         ├─ Invalid ──► Return 422 Error
         │
         │ Valid
         ▼
┌────────────────────────────────────┐
│  Logging & Tracking                │
│  - Log translation request         │
│  - Record target language          │
└────────┬─────────────────────────────┘
         │
         ▼
┌────────────────────────────────────┐
│  Prompt Engineering                │
│  - Create professional prompt      │
│  - Include translation instructions│
│  - Format LLM input                │
└────────┬─────────────────────────────┘
         │
         ▼
┌────────────────────────────────────┐
│  Gemini API Call                   │
│  model.generate_content(prompt)    │
│  - Send HTTPS request              │
│  - Authenticate with API key       │
│  - Receive LLM response            │
└────────┬─────────────────────────────┘
         │
         ├─ API Error ──► Return 500 Error
         │
         │ Success
         ▼
┌────────────────────────────────────┐
│  Response Processing               │
│  - Extract translated text         │
│  - Validate non-empty response     │
│  - Format output                   │
└────────┬─────────────────────────────┘
         │
         ├─ Empty ──► Return 500 Error
         │
         │ Valid
         ▼
┌────────────────────────────────────┐
│  Build Response Object             │
│  {                                 │
│    "translated_text": "...",       │
│    "original_text": "...",         │
│    "source_language": "...",       │
│    "target_language": "...",       │
│    "model": "..."                  │
│  }                                 │
└────────┬─────────────────────────────┘
         │
         ▼
┌────────────────────────────────────┐
│  Return JSON Response (HTTP 200)   │
│  Content-Type: application/json    │
└────────┬─────────────────────────────┘
         │
         ▼
┌──────────────────────────────────────────┐
│  Client Receives Translation             │
│  Display result to user                  │
└──────────────────────────────────────────┘
```

---

## Component Architecture

### 1. **Client Layer**
- Web browsers, GUI applications, CLI tools
- Sends HTTP requests with JSON payloads
- Receives formatted JSON responses

### 2. **API Server Layer (Uvicorn)**
- ASGI-compliant web server
- Handles concurrent requests
- Supports multiple workers in production
- Runs FastAPI application

### 3. **FastAPI Application**
Key components:
- **Route Handlers**: Process HTTP requests and responses
- **Pydantic Models**: Validate and serialize data
- **Middleware**: CORS support, error handling
- **Dependencies**: Gemini API configuration

### 4. **Gemini LLM Service**
- Google's generative AI API
- Model: gemini-2.5-flash (fast, economical)
- 100+ language support
- HTTPS-secured communication

---

## Request/Response Models

### TranslateRequest
```python
{
    "text": str,           # Required, 1-10,000 characters
    "source_lang": str | None,  # Optional
    "target_lang": str     # Required
}
```

### TranslateResponse
```python
{
    "translated_text": str,      # Translated output
    "original_text": str,        # Input text (for reference)
    "source_language": str | None,  # Source language
    "target_language": str,      # Target language
    "model": str                 # Model used (gemini-2.5-flash)
}
```

---

## Technology Stack

| Component | Technology | Purpose |
|-----------|-----------|---------|
| Runtime | Python 3.10+ | Programming language |
| Web Framework | FastAPI | REST API development |
| ASGI Server | Uvicorn | Application server |
| AI Backend | Google Generative AI | LLM service |
| Data Validation | Pydantic | Input/output validation |
| HTTP Client | google.generativeai | API integration |
| Logging | Python logging | Application monitoring |

---

## Security Architecture

### Authentication
- API Key-based authentication (GEMINI_API_KEY)
- Stored in environment variables
- Never exposed in code or logs

### Data Protection
- HTTPS encryption for all external API calls
- Input validation to prevent injection attacks
- Error messages without sensitive information

### Best Practices
- No credentials in version control
- Rate limiting (recommended for production)
- Request/response logging without sensitive data

---

## Scalability Considerations

### Horizontal Scaling
```bash
# Multiple workers for concurrent request handling
uvicorn app:app --workers 4 --host 0.0.0.0
```

### Vertical Scaling
- Upgrade server hardware (RAM, CPU)
- Optimize Gemini API quotas and limits
- Implement caching for repeated translations

### Production Deployment
- Use Gunicorn with Uvicorn workers
- Deploy behind load balancer (nginx, HAProxy)
- Use container orchestration (Kubernetes)

---

## Error Handling Strategy

```
Request
   │
   ├─ Validation Error (422) ──────► Return validation error
   │
   ├─ API Key Missing (500) ───────► Return configuration error
   │
   ├─ Gemini API Error (500) ──────► Return API error
   │
   ├─ Empty Response (500) ────────► Return translation error
   │
   └─ Success (200) ───────────────► Return translation result
```

---

## Environment Configuration

```
Development:
  - GEMINI_API_KEY=<api_key>
  - GEMINI_MODEL=gemini-2.5-flash
  - uvicorn app:app --reload

Staging:
  - GEMINI_API_KEY=<api_key>
  - GEMINI_MODEL=gemini-1.5-pro  (optional)
  - uvicorn app:app --port 8000 --workers 2

Production:
  - GEMINI_API_KEY=<api_key> (from secrets manager)
  - GEMINI_MODEL=gemini-2.5-flash
  - uvicorn app:app --port 8000 --workers 4
  - Behind load balancer with HTTPS/TLS
```

---

## Performance Characteristics

| Metric | Expected Value | Notes |
|--------|---|---|
| API Response Time | 1-3 seconds | Depends on text length and LLM inference |
| Throughput (single worker) | 10-20 RPS | Requests per second |
| Throughput (4 workers) | 40-80 RPS | Linear scaling expected |
| Memory Usage | ~500MB base | Per worker: +100-200MB |
| Concurrent Connections | High (100+) | Limited by worker count |

---

## Monitoring & Logging

- **Application Logs**: Track requests, translations, errors
- **Health Endpoint**: `/health` for service monitoring
- **Error Tracking**: Detailed error messages for debugging
- **Performance Metrics**: Response times, throughput tracking

---

## Diagram Summary

The architecture implements:
1. ✅ **Separation of Concerns**: Client, API, and LLM layers
2. ✅ **Request Validation**: Pydantic models ensure data integrity
3. ✅ **Error Handling**: Comprehensive error management
4. ✅ **Security**: API key management and data protection
5. ✅ **Scalability**: Multi-worker support and load distribution
6. ✅ **Monitoring**: Health checks and logging

---

**Architecture Version:** 1.0.0  
**Last Updated:** February 2026
