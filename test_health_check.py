#!/usr/bin/env python3
"""
Health Check Test Script for Railway Deployment
Tests the health check endpoint to ensure Railway deployment will pass
"""

import requests
import time
import sys
import os
from urllib.parse import urljoin

def test_health_endpoint(base_url="http://localhost:8080"):
    """Test the health check endpoint"""
    health_url = urljoin(base_url, "/health")
    
    print(f"Testing health endpoint: {health_url}")
    
    try:
        response = requests.get(health_url, timeout=10)
        
        print(f"Status Code: {response.status_code}")
        print(f"Headers: {dict(response.headers)}")
        print(f"Response: {response.text}")
        
        if response.status_code == 200:
            print("✅ Health check PASSED - Railway will accept this")
            return True
        else:
            print("❌ Health check FAILED - Railway will reject this")
            return False
            
    except requests.exceptions.ConnectionError:
        print("❌ Connection failed - Server not running or port blocked")
        return False
    except requests.exceptions.Timeout:
        print("❌ Request timeout - Server too slow to respond")
        return False
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return False

def test_root_endpoint(base_url="http://localhost:8080"):
    """Test the root endpoint"""
    try:
        response = requests.get(base_url, timeout=5)
        print(f"Root endpoint status: {response.status_code}")
        print(f"Root response: {response.text}")
        return response.status_code == 200
    except Exception as e:
        print(f"Root endpoint error: {e}")
        return False

def main():
    """Main test function"""
    print("🔍 Railway Health Check Validator")
    print("=" * 40)
    
    # Test with different possible URLs
    test_urls = [
        "http://localhost:8080",
        "http://127.0.0.1:8080"
    ]
    
    # Check if PORT env var is set differently
    port = os.getenv('PORT', '8080')
    if port != '8080':
        test_urls.append(f"http://localhost:{port}")
    
    success = False
    
    for url in test_urls:
        print(f"\n🌐 Testing with base URL: {url}")
        print("-" * 30)
        
        # Test health endpoint
        health_ok = test_health_endpoint(url)
        
        # Test root endpoint
        root_ok = test_root_endpoint(url)
        
        if health_ok:
            success = True
            print(f"✅ SUCCESS: Health check working on {url}")
            break
        else:
            print(f"❌ FAILED: Health check not working on {url}")
    
    print("\n" + "=" * 40)
    if success:
        print("🎉 RESULT: Your bot will PASS Railway health checks!")
        print("💡 Deploy with confidence - Railway will detect your service as healthy")
    else:
        print("⚠️  RESULT: Health check issues detected")
        print("💡 Make sure your bot is running before deploying to Railway")
        print("💡 Railway needs the /health endpoint to return HTTP 200")
    
    return 0 if success else 1

if __name__ == "__main__":
    sys.exit(main())
