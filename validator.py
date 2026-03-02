from bs4 import BeautifulSoup

def validate_output(sections: dict):
    """
    Validate generated HTML, CSS, and JS sections.
    Returns a list of warnings/errors (empty list if all valid).
    """
    issues = []
    
    # Validate HTML
    if not sections.get("html"):
        issues.append("HTML section is empty")
    else:
        html = sections["html"]
        try:
            soup = BeautifulSoup(html, "html.parser")
            
            # Check for basic HTML structure
            if not soup.find("html") and not html.startswith("<!DOCTYPE"):
                issues.append("HTML might be missing DOCTYPE or html tag")
            
            # Check for head and body
            if not soup.find("head"):
                issues.append("HTML missing <head> section")
            if not soup.find("body"):
                issues.append("HTML missing <body> section")
            
            # Check for main content
            if not soup.find(["main", "section", "div"]):
                issues.append("HTML missing main content container")
        
        except Exception as e:
            issues.append(f"HTML parsing error: {str(e)}")
    
    # Validate CSS
    if not sections.get("css"):
        issues.append("CSS section is empty - ensure styling is included")
    else:
        css = sections["css"]
        if "{" not in css or "}" not in css:
            issues.append("CSS might be malformed")
    
    # Validate JS (optional)
    if not sections.get("js"):
        issues.append("JS section is empty - consider adding interactivity")
    
    return issues


def validate_html(html: str):
    """
    Validate HTML content (deprecated - use validate_output instead).
    """
    try:
        soup = BeautifulSoup(html, "html.parser")
        errors = []
        
        if not soup.find("html"):
            errors.append("Missing <html> tag")
        
        return errors
    except:
        return ["Invalid HTML"]
