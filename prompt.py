from layouts import LAYOUTS

STYLE_MODES = {
    "css": "Use inline <style> tags with modern CSS (CSS Grid/Flexbox). Create responsive design.",
    "tailwind": "Use Tailwind CSS utility classes. Do NOT create custom CSS. Design should be responsive and modern.",
    "shadcn": "Use HTML with shadcn/ui style components. Use semantic HTML and proper ARIA attributes."
}

def build_prompt(data):
    pages_list = ", ".join(data.pages) if data.pages else "home"
    
    return f"""Generate a complete, production-ready landing page for the following requirements:

**Business Information:**
- Type: {data.business_type}
- Target Audience: {data.audience}
- Value Proposition: {data.value_proposition}
- Call-to-Action: {data.cta}

**Design Requirements:**
- Layout Style: {data.layout}
- Styling Mode: {STYLE_MODES.get(data.style_mode, STYLE_MODES['css'])}
- Pages to Create: {pages_list}

**Layout Guidelines:**
{LAYOUTS.get(data.layout, LAYOUTS['saas'])}

**Output Format (CRITICAL):**
You MUST output in this EXACT format with these EXACT separators:

===HTML===
[Complete HTML code here. Include all pages. Use semantic HTML. Make it fully functional.]
===HTML===

===CSS===
[Complete CSS code here. Style all elements. Make it responsive. Include mobile-first design.]
===CSS===

===JS===
[Complete JavaScript code here. Add interactivity, smooth scrolling, form handling, animations.]
===JS===

**Important Rules:**
- Output ONLY code. No markdown, no backticks, no explanations
- HTML must be complete and valid (include <!DOCTYPE html>, meta tags, etc.)
- CSS must be complete and handle all responsive breakpoints
- JavaScript should be vanilla JS (no frameworks unless necessary)
- Ensure all interactive elements work smoothly
- Make the design modern, professional, and aligned with the business type
- Use proper color schemes and typography

Generate the landing page now:"""
