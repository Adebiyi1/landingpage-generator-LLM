#!/usr/bin/env python3
"""
Test script to verify the landing page generator works correctly.
Run this after starting the API server with: python app.py
"""

import json
import requests
import sys
from pathlib import Path

API_URL = "http://localhost:8000"

def test_api_connection():
    """Test if the API is running."""
    print("Testing API connection...")
    try:
        response = requests.get(f"{API_URL}/", timeout=5)
        if response.status_code == 200:
            print("✓ API is running")
            print(f"  Response: {response.json()}")
            return True
    except requests.ConnectionError:
        print("✗ Cannot connect to API")
        print(f"  Make sure the API is running: python app.py")
        return False

def test_generate_saas():
    """Test SaaS landing page generation."""
    print("\n📝 Testing SaaS Landing Page Generation...")
    
    payload = {
        "business_type": "AI Productivity Tool",
        "audience": "Remote workers and small teams",
        "value_proposition": "Automate your workflow and save 10 hours per week",
        "cta": "Start Free Trial",
        "layout": "saas",
        "style_mode": "css",
        "pages": ["home", "features", "pricing"]
    }
    
    try:
        response = requests.post(
            f"{API_URL}/generate",
            json=payload,
            timeout=60
        )
        
        if response.status_code == 200:
            data = response.json()
            print("✓ Generation successful")
            
            # Check response structure
            required_keys = ["status", "html", "css", "js"]
            for key in required_keys:
                if key in data:
                    content_length = len(data[key])
                    print(f"  • {key}: {content_length} characters")
                else:
                    print(f"  ✗ Missing {key}")
            
            # Save files
            if "html" in data:
                Path("generated_index.html").write_text(data["html"])
                print("\n  Saved: generated_index.html")
            
            if "css" in data:
                Path("generated_style.css").write_text(data["css"])
                print("  Saved: generated_style.css")
            
            if "js" in data:
                Path("generated_script.js").write_text(data["js"])
                print("  Saved: generated_script.js")
            
            return True
        else:
            print(f"✗ API returned status {response.status_code}")
            print(f"  Response: {response.text}")
            return False
    
    except requests.Timeout:
        print("✗ Request timed out (generation took too long)")
        return False
    except Exception as e:
        print(f"✗ Error: {e}")
        return False

def test_generate_web3():
    """Test Web3 landing page generation."""
    print("\n📝 Testing Web3 Landing Page Generation...")
    
    payload = {
        "business_type": "Decentralized Finance Protocol",
        "audience": "Crypto investors and developers",
        "value_proposition": "Earn 25% APY on staked assets with zero fees",
        "cta": "Connect Wallet",
        "layout": "web3",
        "style_mode": "tailwind",
        "pages": ["home"]
    }
    
    try:
        response = requests.post(
            f"{API_URL}/generate",
            json=payload,
            timeout=60
        )
        
        if response.status_code == 200:
            data = response.json()
            print("✓ Web3 page generated successfully")
            print(f"  HTML: {len(data.get('html', ''))} characters")
            return True
        else:
            print(f"✗ Failed with status {response.status_code}")
            return False
    
    except Exception as e:
        print(f"✗ Error: {e}")
        return False

def test_generate_agency():
    """Test Agency landing page generation."""
    print("\n📝 Testing Agency Landing Page Generation...")
    
    payload = {
        "business_type": "Digital Marketing Agency",
        "audience": "Small to medium businesses",
        "value_proposition": "Grow your online presence with data-driven strategies",
        "cta": "Schedule Consultation",
        "layout": "agency",
        "style_mode": "css",
        "pages": ["home", "services", "about", "contact"]
    }
    
    try:
        response = requests.post(
            f"{API_URL}/generate",
            json=payload,
            timeout=60
        )
        
        if response.status_code == 200:
            data = response.json()
            print("✓ Agency page generated successfully")
            print(f"  HTML: {len(data.get('html', ''))} characters")
            return True
        else:
            print(f"✗ Failed with status {response.status_code}")
            return False
    
    except Exception as e:
        print(f"✗ Error: {e}")
        return False

def test_invalid_input():
    """Test error handling with invalid input."""
    print("\n📝 Testing Error Handling...")
    
    # Missing required field
    payload = {
        "business_type": "Test",
        # missing value_proposition
        "layout": "invalid_layout"
    }
    
    try:
        response = requests.post(
            f"{API_URL}/generate",
            json=payload,
            timeout=10
        )
        
        if response.status_code != 200:
            print("✓ API correctly rejected invalid input")
            return True
        else:
            print("✗ API should have rejected invalid input")
            return False
    
    except Exception as e:
        print(f"✗ Error: {e}")
        return False

def main():
    print("\n" + "="*60)
    print("  Landing Page Generator - Test Suite")
    print("="*60)
    
    # Test API connection
    if not test_api_connection():
        print("\n❌ API is not running. Start it with: python app.py")
        return 1
    
    # Run tests
    results = []
    results.append(("API Connection", True))
    results.append(("Invalid Input Handling", test_invalid_input()))
    results.append(("SaaS Generation", test_generate_saas()))
    results.append(("Web3 Generation", test_generate_web3()))
    results.append(("Agency Generation", test_generate_agency()))
    
    # Print summary
    print("\n" + "="*60)
    print("  Test Summary")
    print("="*60)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for name, result in results:
        status = "✓" if result else "✗"
        print(f"{status} {name}")
    
    print(f"\n{passed}/{total} tests passed\n")
    
    if passed == total:
        print("🎉 All tests passed!")
        print("\nYour landing page generator is ready to use!")
        print("Open index.html in your browser to start generating.")
        return 0
    else:
        print("⚠ Some tests failed. Check the output above.")
        return 1

if __name__ == "__main__":
    sys.exit(main())
