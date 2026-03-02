#!/usr/bin/env python3
"""
Setup Validation Script
Checks if all dependencies and configurations are correct.
"""

import os
import sys
import subprocess
from pathlib import Path

def print_section(title):
    print(f"\n{'='*60}")
    print(f"  {title}")
    print(f"{'='*60}\n")

def check_python_version():
    print_section("Checking Python Version")
    version = f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}"
    print(f"✓ Python version: {version}")
    if sys.version_info < (3, 8):
        print("✗ Python 3.8+ is required")
        return False
    return True

def check_dependencies():
    print_section("Checking Python Dependencies")
    
    required = [
        "fastapi",
        "uvicorn", 
        "pydantic",
        "openai",
        "beautifulsoup4",
        "dotenv"
    ]
    
    missing = []
    for package in required:
        try:
            __import__(package.replace("-", "_"))
            print(f"✓ {package}")
        except ImportError:
            print(f"✗ {package} (missing)")
            missing.append(package)
    
    if missing:
        print(f"\nInstall missing packages:")
        print(f"  pip install {' '.join(missing)}")
        return False
    return True

def check_env_file():
    print_section("Checking Environment Configuration")
    
    env_path = Path(".env")
    if not env_path.exists():
        print("✗ .env file not found")
        print("\nCreate .env from .env.example:")
        print("  cp .env.example .env")
        return False
    
    print("✓ .env file exists")
    
    # Check required env vars
    from dotenv import load_dotenv
    load_dotenv()
    
    required_vars = ["LLAMA_API_URL", "MODEL_NAME"]
    
    if os.getenv("LLAMA_API_KEY") or os.getenv("HF_TOKEN") or os.getenv("OPENAI_API_KEY"):
        print("✓ API key configured")
    else:
        print("✗ No API key found (LLAMA_API_KEY, HF_TOKEN, or OPENAI_API_KEY)")
        return False
    
    api_url = os.getenv("LLAMA_API_URL")
    print(f"✓ API URL: {api_url}")
    
    model_name = os.getenv("MODEL_NAME")
    print(f"✓ Model: {model_name}")
    
    return True

def check_files():
    print_section("Checking Project Files")
    
    required_files = [
        "app.py",
        "model.py",
        "prompt.py",
        "schemas.py",
        "utils.py",
        "validator.py",
        "layouts.py",
        "index.html",
        "requirements.txt"
    ]
    
    missing = []
    for file in required_files:
        if Path(file).exists():
            print(f"✓ {file}")
        else:
            print(f"✗ {file} (missing)")
            missing.append(file)
    
    return len(missing) == 0

def test_ollama():
    print_section("Testing Ollama Connection (if configured)")
    
    api_url = os.getenv("LLAMA_API_URL", "http://localhost:11434/v1")
    
    if "11434" in api_url:
        try:
            import requests
            response = requests.get("http://localhost:11434/api/tags", timeout=2)
            if response.status_code == 200:
                print("✓ Ollama is running and accessible")
                models = response.json().get("models", [])
                if models:
                    print(f"✓ Available models: {[m['name'] for m in models]}")
                else:
                    print("⚠ No models found. Run: ollama pull llama2")
                return True
            else:
                print(f"✗ Ollama responded with status {response.status_code}")
        except Exception as e:
            print(f"⚠ Ollama not accessible: {e}")
            print("  Download from: https://ollama.ai")
            print("  Or configure HF_TOKEN or OPENAI_API_KEY in .env")
            return False
    else:
        print("⚠ Not using Ollama (checking other API...)")
        if os.getenv("HF_TOKEN"):
            print("✓ HuggingFace token configured")
        elif os.getenv("OPENAI_API_KEY"):
            print("✓ OpenAI API key configured")
        return True

def main():
    print("\n🔧 Landing Page Generator - Setup Validator")
    print("=" * 60)
    
    from dotenv import load_dotenv
    load_dotenv()
    
    checks = [
        ("Python Version", check_python_version),
        ("Dependencies", check_dependencies),
        ("Environment File", check_env_file),
        ("Project Files", check_files),
        ("API Connection", test_ollama),
    ]
    
    results = []
    for name, check in checks:
        try:
            result = check()
            results.append((name, result))
        except Exception as e:
            print(f"✗ Error checking {name}: {e}")
            results.append((name, False))
    
    print_section("Summary")
    
    passed = sum(1 for _, r in results if r)
    total = len(results)
    
    for name, result in results:
        status = "✓" if result else "✗"
        print(f"{status} {name}")
    
    print(f"\n{passed}/{total} checks passed\n")
    
    if passed == total:
        print("🎉 Everything looks good! Run the app with:")
        print("   python app.py")
        print("\nThen open index.html in your browser")
        return 0
    else:
        print("⚠ Please fix the issues above before running the app")
        return 1

if __name__ == "__main__":
    sys.exit(main())
