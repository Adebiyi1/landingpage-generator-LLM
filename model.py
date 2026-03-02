import os
from openai import OpenAI

def generate(prompt, max_tokens=4096):
    """
    Generate landing page code using LLM API.
    Supports multiple API providers via OpenAI-compatible interface.
    """
    
    api_key = os.environ.get("LLAMA_API_KEY") or os.environ.get("HF_TOKEN") or os.environ.get("OPENAI_API_KEY")
    base_url = os.environ.get("LLAMA_API_URL", "http://localhost:8000/v1")
    model_name = os.environ.get("MODEL_NAME", "meta-llama/Llama-3.1-8B-Instruct")
    
    if not api_key:
        raise ValueError(
            "LLM API key not found. Set one of: LLAMA_API_KEY, HF_TOKEN, or OPENAI_API_KEY"
        )
    
    client = OpenAI(
        api_key=api_key,
        base_url=base_url
    )
    
    response = client.chat.completions.create(
        model=model_name,
        messages=[
            {
                "role": "system",
                "content": "You are a senior frontend engineer. Output ONLY valid HTML, CSS, and JavaScript code with no markdown, no explanations, no backticks."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        max_tokens=max_tokens,
        temperature=0.3,
        top_p=0.9
    )
    
    return response.choices[0].message.content