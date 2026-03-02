from pydantic import BaseModel, Field, field_validator
from typing import List, Optional

class LandingRequest(BaseModel):
    """
    Request schema for landing page generation.
    
    Attributes:
        business_type: Type of business (SaaS, Agency, E-commerce, etc.)
        audience: Target audience description
        value_proposition: What makes the business unique
        cta: Call-to-action text (e.g., "Get Started")
        layout: Layout template - saas | web3 | agency
        style_mode: Styling approach - css | tailwind | shadcn
        pages: List of pages to include - home | features | pricing | about | contact
    """
    
    business_type: str = Field(
        ..., 
        min_length=3, 
        max_length=100,
        description="Type of business or service"
    )
    audience: str = Field(
        default="General audience",
        max_length=200,
        description="Description of target audience"
    )
    value_proposition: str = Field(
        ..., 
        min_length=10, 
        max_length=500,
        description="Core value proposition"
    )
    cta: str = Field(
        default="Get Started",
        max_length=50,
        description="Call-to-action button text"
    )
    layout: str = Field(
        default="saas",
        description="Page layout style"
    )
    style_mode: str = Field(
        default="css",
        description="CSS styling approach"
    )
    pages: Optional[List[str]] = Field(
        default=["home"],
        description="Pages to include in the landing site"
    )
    
    @field_validator('layout')
    @classmethod
    def validate_layout(cls, v):
        valid_layouts = ["saas", "web3", "agency"]
        if v not in valid_layouts:
            raise ValueError(f"layout must be one of {valid_layouts}")
        return v
    
    @field_validator('style_mode')
    @classmethod
    def validate_style(cls, v):
        valid_styles = ["css", "tailwind", "shadcn"]
        if v not in valid_styles:
            raise ValueError(f"style_mode must be one of {valid_styles}")
        return v
    
    @field_validator('pages')
    @classmethod
    def validate_pages(cls, v):
        if not v:
            v = ["home"]
        valid_pages = ["home", "features", "pricing", "about", "contact"]
        invalid = set(v) - set(valid_pages)
        if invalid:
            raise ValueError(f"Invalid pages: {invalid}. Must be from {valid_pages}")
        return v


class GenerationResponse(BaseModel):
    """Response schema for generated landing page."""
    
    status: str = Field(description="Generation status")
    html: str = Field(description="Generated HTML code")
    css: str = Field(description="Generated CSS code")
    js: str = Field(description="Generated JavaScript code")