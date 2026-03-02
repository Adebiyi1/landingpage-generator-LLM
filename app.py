from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from model import generate
from prompt import build_prompt
from schemas import LandingRequest, GenerationResponse
from utils import extract_sections
from validator import validate_output
import traceback

app = FastAPI(
    title="Landing Page Generator",
    description="AI-powered landing page generation API",
    version="1.0.0"
)

# Enable CORS for frontend requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/generate", response_model=GenerationResponse)
def generate_site(req: LandingRequest):
    """
    Generate a landing page based on user input.
    
    Parameters:
        - business_type: Type of business (required)
        - value_proposition: What makes it unique (required)
        - audience: Target audience (optional)
        - cta: Call-to-action text (optional, default: "Get Started")
        - layout: Page layout - saas | web3 | agency (optional, default: "saas")
        - style_mode: Styling - css | tailwind | shadcn (optional, default: "css")
        - pages: List of pages to include (optional, default: ["home"])
    
    Returns:
        - status: "success"
        - html: Complete HTML code
        - css: Complete CSS code
        - js: Complete JavaScript code
    """
    try:
        # Validate input
        if not req.business_type or not req.value_proposition:
            raise HTTPException(status_code=400, detail="business_type and value_proposition are required")
        
        if not req.pages:
            req.pages = ["home"]
        
        if not req.style_mode:
            req.style_mode = "css"
        
        if not req.layout:
            req.layout = "saas"
        
        # Build prompt and generate
        prompt = build_prompt(req)
        output = generate(prompt)
        
        # Extract sections
        sections = extract_sections(output)
        
        # Validate output
        errors = validate_output(sections)
        if errors:
            return JSONResponse(
                status_code=422,
                content={"warning": "Validation issues", "issues": errors, "content": sections}
            )
        
        return {
            "status": "success",
            "html": sections["html"],
            "css": sections["css"],
            "js": sections["js"]
        }
    
    except Exception as e:
        print(traceback.format_exc())
        raise HTTPException(status_code=500, detail=f"Generation failed: {str(e)}")

@app.get("/")
def root():
    return {
        "message": "Landing Page Generator API",
        "endpoint": "/generate",
        "method": "POST",
        "docs": "/docs"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)


