#!/usr/bin/env python3
"""
Launch Script for Landing Page Generator
This script sets up and runs the entire application.
"""

import subprocess
import sys
import os
from pathlib import Path
import time

def print_banner():
    banner = """
    ╔═══════════════════════════════════════════════╗
    ║                                               ║
    ║     🎨 LANDING PAGE GENERATOR 🎨             ║
    ║                                               ║
    ║     AI-Powered Landing Page Creation          ║
    ║                                               ║
    ╚═══════════════════════════════════════════════╝
    """
    print(banner)

def check_python():
    """Check Python version."""
    print("📋 Checking Python version...")
    if sys.version_info < (3, 8):
        print("❌ Python 3.8+ required")
        return False
    print(f"✅ Python {sys.version_info.major}.{sys.version_info.minor} found")
    return True

def check_dependencies():
    """Check if dependencies are installed."""
    print("\n📦 Checking dependencies...")
    
    required = ["fastapi", "uvicorn", "openai"]
    missing = []
    
    for package in required:
        try:
            __import__(package.replace("-", "_"))
            print(f"  ✅ {package}")
        except ImportError:
            print(f"  ❌ {package} missing")
            missing.append(package)
    
    if missing:
        print("\n⚠️  Installing missing packages...")
        subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"], check=False)
        return True
    
    return True

def check_env():
    """Check environment configuration."""
    print("\n🔐 Checking API configuration...")
    
    env_file = Path(".env")
    if not env_file.exists():
        print("⚠️  .env file not found")
        print("   Creating .env from .env.example...")
        
        example = Path(".env.example")
        if example.exists():
            env_file.write_text(example.read_text())
            print("   ✅ .env created")
        else:
            print("   ❌ .env.example not found")
            return False
    else:
        print("✅ .env file found")
    
    return True

def start_api():
    """Start the FastAPI server."""
    print("\n🚀 Starting API server...")
    print("━" * 50)
    
    try:
        # Run the FastAPI app
        subprocess.run([
            sys.executable,
            "app.py"
        ])
    except KeyboardInterrupt:
        print("\n\n👋 Server stopped")
        sys.exit(0)
    except Exception as e:
        print(f"❌ Error starting server: {e}")
        sys.exit(1)

def main():
    print_banner()
    
    # Run checks
    if not check_python():
        sys.exit(1)
    
    if not check_dependencies():
        sys.exit(1)
    
    if not check_env():
        print("\n❌ Configuration failed")
        sys.exit(1)
    
    # Show instructions
    print("\n" + "="*50)
    print("✅ Setup complete! Starting server...")
    print("="*50)
    print("""
    📍 API will run on: http://localhost:8000
    
    🌐 What to do next:
    1. Open index.html in your browser
    2. Or visit http://localhost:8000/docs (API docs)
    
    ⚙️  API Configuration:
    Edit .env to change:
    - LLAMA_API_URL (API endpoint)
    - MODEL_NAME (LLM model)
    - API_KEY (authentication)
    
    🛑 To stop the server: Press Ctrl+C
    """)
    print("="*50)
    print()
    
    # Start the server
    start_api()

if __name__ == "__main__":
    main()
