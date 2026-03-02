# 🏗️ Landing Page Generator - Architecture & Data Flow

## System Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                      USER INTERFACE LAYER                        │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │              index.html (Web Browser)                    │  │
│  │  ┌────────────────────────────────────────────────────┐  │  │
│  │  │  Business Info Form                                │  │  │
│  │  │  ├─ Business Type                                  │  │  │
│  │  │  ├─ Target Audience                                │  │  │
│  │  │  ├─ Value Proposition                              │  │  │
│  │  │  ├─ CTA Text                                       │  │  │
│  │  │  ├─ Layout Style (SaaS/Web3/Agency)                │  │  │
│  │  │  ├─ Styling Mode (CSS/Tailwind/shadcn)             │  │  │
│  │  │  └─ Pages Selection (Home/Features/Pricing/etc)    │  │  │
│  │  └────────────────────────────────────────────────────┘  │  │
│  │                                                          │  │
│  │  ┌────────────────────────────────────────────────────┐  │  │
│  │  │  Preview Tabs                                      │  │  │
│  │  │  ├─ HTML Code Preview                              │  │  │
│  │  │  ├─ CSS Code Preview                               │  │  │
│  │  │  ├─ JS Code Preview                                │  │  │
│  │  │  └─ Live Render (iFrame)                           │  │  │
│  │  └────────────────────────────────────────────────────┘  │  │
│  │                                                          │  │
│  │  Download Buttons: [📥 HTML] [📥 CSS] [📥 JS]          │  │
│  └──────────────────────────────────────────────────────────┘  │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
                                 │
                    HTTP POST /generate
                         (JSON)
                                 │
                                 ▼
┌─────────────────────────────────────────────────────────────────┐
│                   API SERVER LAYER (FastAPI)                     │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │  app.py - Request Handler                                │  │
│  │  ├─ CORS Middleware                                      │  │
│  │  ├─ Request Validation (Pydantic)                        │  │
│  │  ├─ Route: POST /generate                                │  │
│  │  │  ├─ Validate input                                    │  │
│  │  │  ├─ Call build_prompt()                               │  │
│  │  │  ├─ Call generate()                                   │  │
│  │  │  ├─ Call extract_sections()                           │  │
│  │  │  ├─ Call validate_output()                            │  │
│  │  │  └─ Return response                                   │  │
│  │  └─ Route: GET /                                         │  │
│  │  └─ Route: GET /docs (Swagger UI)                        │  │
│  └──────────────────────────────────────────────────────────┘  │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
                                 │
     ┌───────────────────────────┼───────────────────────────┐
     │                           │                           │
     ▼                           ▼                           ▼
┌──────────────┐    ┌──────────────┐    ┌──────────────┐
│ prompt.py    │    │ schemas.py   │    │ validator.py │
│              │    │              │    │              │
│ build_prompt │    │ LandingRequest   │ validate_output
│              │    │              │    │              │
│ Returns:     │    │ Validates:   │    │ Checks:      │
│ ├─ Layout    │    │ ├─ Type      │    │ ├─ HTML      │
│ ├─ Styles    │    │ ├─ Length    │    │ ├─ CSS       │
│ ├─ Pages     │    │ ├─ Required  │    │ └─ JS        │
│ └─ Business  │    │ └─ Values    │    │              │
│   Details    │    │              │    │              │
└──────────────┘    └──────────────┘    └──────────────┘
     │
     └─────────────────────────────────────┐
                                           │
                                           ▼
                          ┌────────────────────────────┐
                          │  prompt.py - Formatted    │
                          │  System + User Messages   │
                          └────────────────────────────┘
                                           │
                                           ▼
┌─────────────────────────────────────────────────────────────────┐
│                   LLM INTEGRATION LAYER                          │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │  model.py - OpenAI-Compatible Client                     │  │
│  │                                                          │  │
│  │  Checks for API key (in order):                          │  │
│  │  1. LLAMA_API_KEY (Ollama)                               │  │
│  │  2. HF_TOKEN (HuggingFace)                               │  │
│  │  3. OPENAI_API_KEY (OpenAI)                              │  │
│  │                                                          │  │
│  │  Configurable:                                           │  │
│  │  - LLAMA_API_URL (default: http://localhost:8000/v1)    │  │
│  │  - MODEL_NAME (default: meta-llama/Llama-3.1-8B)        │  │
│  └──────────────────────────────────────────────────────────┘  │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
                                 │
    ┌────────────────────────────┼────────────────────────────┐
    │                            │                            │
    ▼                            ▼                            ▼
┌──────────────┐    ┌──────────────┐    ┌──────────────┐
│  OLLAMA      │    │ HUGGINGFACE  │    │   OPENAI     │
│  (Local)     │    │  (Cloud)     │    │  (Cloud)     │
│              │    │              │    │              │
│ localhost:   │    │ api-         │    │ api.openai   │
│ 11434/v1     │    │ inference... │    │ .com/v1      │
│              │    │              │    │              │
│ Free         │    │ Free Tier    │    │ Paid API     │
│ No Internet  │    │ Some Credits │    │ Best Quality │
└──────────────┘    └──────────────┘    └──────────────┘
                                 │
                    ┌────────────┴────────────┐
                    │                         │
                    ▼                         ▼
            Formatted LLM Output      Formatted LLM Output
            (HTML/CSS/JS Blocks)      (HTML/CSS/JS Blocks)
                    │                         │
                    └────────────┬────────────┘
                                 │
                                 ▼
┌─────────────────────────────────────────────────────────────────┐
│                   OUTPUT PROCESSING LAYER                        │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │  utils.py - extract_sections()                           │  │
│  │  ├─ Parse LLM response                                   │  │
│  │  ├─ Extract ===HTML=== ... ===HTML===                   │  │
│  │  ├─ Extract ===CSS=== ... ===CSS===                     │  │
│  │  ├─ Extract ===JS=== ... ===JS===                       │  │
│  │  └─ Return sections dict                                │  │
│  └──────────────────────────────────────────────────────────┘  │
│                                                                  │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │  validator.py - validate_output()                        │  │
│  │  ├─ Check HTML validity                                  │  │
│  │  ├─ Check CSS syntax                                     │  │
│  │  ├─ Check JS structure                                   │  │
│  │  └─ Return warnings (if any)                             │  │
│  └──────────────────────────────────────────────────────────┘  │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
                                 │
                                 ▼
┌─────────────────────────────────────────────────────────────────┐
│                    RESPONSE LAYER                                │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  {                                                              │
│    "status": "success",                                         │
│    "html": "<!DOCTYPE html>...",                                │
│    "css": "body { ... }",                                       │
│    "js": "document.addEventListener(...)"                       │
│  }                                                              │
│                                                                  │
│  HTTP 200 OK                                                    │
│  Content-Type: application/json                                 │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
                                 │
                    HTTP Response (JSON)
                                 │
                                 ▼
                        Browser (index.html)
                        ├─ Display HTML code
                        ├─ Display CSS code
                        ├─ Display JS code
                        ├─ Render preview
                        └─ Offer downloads
```

---

## Data Flow Sequence Diagram

```
User               Browser              API Server              LLM API
 │                    │                     │                      │
 │─── Fill Form ─────>│                     │                      │
 │                    │                     │                      │
 │                    │─── POST /generate ─>│                      │
 │                    │   (LandingRequest)  │                      │
 │                    │                     │                      │
 │                    │                     │─ Validate Input      │
 │                    │                     │                      │
 │                    │                     │─ Build Prompt        │
 │                    │                     │   (prompt.py)        │
 │                    │                     │                      │
 │                    │                     │─── POST Chat ───────>│
 │                    │                     │   (with system msg)  │
 │                    │                     │                      │
 │                    │                     │<─ LLM Response ──────│
 │                    │                     │   (HTML/CSS/JS)      │
 │                    │                     │                      │
 │                    │                     │─ Extract Sections    │
 │                    │                     │   (utils.py)         │
 │                    │                     │                      │
 │                    │                     │─ Validate Output     │
 │                    │                     │   (validator.py)     │
 │                    │                     │                      │
 │                    │<── JSON Response ───│                      │
 │                    │   {html,css,js}     │                      │
 │                    │                     │                      │
 │<── Display Results ─│                     │                      │
 │                    │                     │                      │
 │─── Click Preview ──>│                     │                      │
 │                    │ (Render in iFrame)  │                      │
 │                    │                     │                      │
 │─── Download File ──>│                     │                      │
 │                    │ (Save to computer)  │                      │
```

---

## Component Interaction Map

```
                    ┌─────────────────┐
                    │   index.html    │
                    │  (Web UI)       │
                    └────────┬────────┘
                             │
                             │ Fetch API
                             ▼
                    ┌─────────────────┐
                    │   app.py        │
                    │ (FastAPI Server)│
                    └────────┬────────┘
                    ┌────────┴────────┐
                    │                 │
                    ▼                 ▼
            ┌────────────────┐  ┌────────────────┐
            │  prompt.py     │  │  schemas.py    │
            │                │  │                │
            │ Build Prompt   │  │ Validate Input │
            └────────┬───────┘  └────────────────┘
                     │
                     ▼
            ┌────────────────┐
            │  model.py      │
            │                │
            │ Call LLM API   │
            └────────┬───────┘
                     │
                     ▼
            ┌────────────────┐
            │  (LLM API)     │
            │                │
            │ Ollama/HF/GPT  │
            └────────┬───────┘
                     │
                     ▼
            ┌────────────────┐
            │  utils.py      │
            │                │
            │ Extract Code   │
            └────────┬───────┘
                     │
                     ▼
            ┌────────────────┐
            │ validator.py   │
            │                │
            │ Validate Output│
            └────────┬───────┘
                     │
                     ▼
            ┌────────────────┐
            │  Response      │
            │                │
            │ {html,css,js}  │
            └────────┬───────┘
                     │
                     ▼
                index.html (Display)
```

---

## Configuration Flow

```
┌─────────────────────────────────────────────┐
│           .env File Configuration            │
├─────────────────────────────────────────────┤
│                                             │
│  OPTION 1: OLLAMA (Local)                   │
│  ├─ LLAMA_API_URL=                         │
│  │  http://localhost:11434/v1              │
│  ├─ LLAMA_API_KEY=ollama                   │
│  └─ MODEL_NAME=llama2                      │
│                                             │
│  OPTION 2: HUGGINGFACE (Cloud)             │
│  ├─ LLAMA_API_URL=                         │
│  │  https://api-inference.huggingface.co   │
│  ├─ HF_TOKEN=your_token                    │
│  └─ MODEL_NAME=meta-llama/Llama-3.1-8B     │
│                                             │
│  OPTION 3: OPENAI (Cloud, Paid)            │
│  ├─ LLAMA_API_URL=                         │
│  │  https://api.openai.com/v1              │
│  ├─ OPENAI_API_KEY=your_key                │
│  └─ MODEL_NAME=gpt-4                       │
│                                             │
└─────────────────────────────────────────────┘
              │
              ▼
    ┌──────────────────┐
    │  model.py        │
    │                  │
    │  Load Config     │
    │  Create Client   │
    │  Set Parameters  │
    └──────────────────┘
              │
              ▼
    ┌──────────────────┐
    │  LLM API Call    │
    │                  │
    │  max_tokens: 4096
    │  temperature: 0.3
    │  top_p: 0.9      │
    └──────────────────┘
```

---

## Error Handling Flow

```
Request Arrives
      │
      ▼
Input Validation (Pydantic)
      │
      ├─ VALID ──> Continue Processing
      │
      └─ INVALID ──> Return 422 Error
                     (validation error)

Processing
      │
      ├─ API Connection Error ──> Return 500
      ├─ API Timeout ────────────> Return 500
      ├─ Invalid Response ───────> Return 500
      └─ Success ─> Continue

Output Validation
      │
      ├─ Valid ───> Return 200 with content
      │
      └─ Issues ──> Return 422 with warnings
                    (but still return content)
```

---

## Deployment Architecture

```
Option 1: Standalone (Local Development)
┌─────────────────────────────────────────┐
│  Your Computer                          │
│  ├─ Python 3.8+                        │
│  ├─ FastAPI + Uvicorn                  │
│  ├─ Browser (index.html)               │
│  └─ Ollama (optional)                  │
└─────────────────────────────────────────┘

Option 2: Server Deployment
┌─────────────────────────────────────────┐
│  Cloud Server (Linux)                   │
│  ├─ Docker Container                   │
│  ├─ Uvicorn on port 8000              │
│  ├─ Nginx Reverse Proxy                │
│  └─ Environment Variables              │
└─────────────────────────────────────────┘

Option 3: Serverless (Cloud Run/Lambda)
┌─────────────────────────────────────────┐
│  Serverless Platform                    │
│  ├─ Container Image                    │
│  ├─ Auto-scaling                       │
│  ├─ No server management               │
│  └─ Pay per request                    │
└─────────────────────────────────────────┘
```

---

This architecture ensures:
✅ **Scalability**: Easy to handle multiple requests
✅ **Flexibility**: Works with different LLM APIs
✅ **Maintainability**: Clear separation of concerns
✅ **Reliability**: Error handling at each layer
✅ **Usability**: Simple, intuitive web interface
