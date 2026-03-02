def extract_sections(text):
    """
    Extract HTML, CSS, and JS sections from LLM output.
    Handles various formatting variations.
    """
    sections = {"html": "", "css": "", "js": ""}
    
    try:
        # Extract HTML section
        if "===HTML===" in text:
            html_start = text.find("===HTML===") + len("===HTML===")
            html_end = text.find("===CSS===", html_start)
            if html_end == -1:
                html_end = text.find("===HTML===", html_start)
            if html_end != -1:
                sections["html"] = text[html_start:html_end].strip()
        
        # Extract CSS section
        if "===CSS===" in text:
            css_start = text.find("===CSS===") + len("===CSS===")
            css_end = text.find("===JS===", css_start)
            if css_end == -1:
                css_end = text.find("===CSS===", css_start)
            if css_end != -1:
                sections["css"] = text[css_start:css_end].strip()
        
        # Extract JS section
        if "===JS===" in text:
            js_start = text.find("===JS===") + len("===JS===")
            js_end = text.find("===END===", js_start)
            if js_end == -1:
                js_end = len(text)
            sections["js"] = text[js_start:js_end].strip()
    
    except Exception as e:
        print(f"Error extracting sections: {e}")
    
    return sections
