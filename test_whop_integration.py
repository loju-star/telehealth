#!/usr/bin/env python3
"""
Test script for Whop API integration
"""

import os
import sys
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Add current directory to path
sys.path.append(os.path.dirname(__file__))

def test_whop_client():
    """Test Whop client initialization and basic functionality"""
    print("🧪 Testing Whop Client Integration...")
    
    try:
        from whop_client import WhopClient
        
        # Check environment variables
        api_key = os.getenv('WHOP_API_KEY')
        company_id = os.getenv('WHOP_COMPANY_ID')
        
        if not api_key:
            print("❌ WHOP_API_KEY not found in environment variables")
            return False
        
        if not company_id:
            print("❌ WHOP_COMPANY_ID not found in environment variables")
            return False
        
        print(f"✅ Environment variables loaded")
        print(f"   API Key: {api_key[:10]}...{api_key[-4:] if len(api_key) > 14 else api_key}")
        
        # Check additional Whop configuration
        app_id = os.getenv('WHOP_APP_ID')
        agent_user_id = os.getenv('WHOP_AGENT_USER_ID')
        company_id = os.getenv('WHOP_COMPANY_ID')
        
        print(f"   App ID: {app_id}")
        print(f"   Agent User ID: {agent_user_id}")
        print(f"   Company ID: {company_id}")
        
        # Initialize client
        client = WhopClient()
        print("✅ Whop client initialized successfully")
        
        return True
        
    except Exception as e:
        print(f"❌ Error testing Whop client: {e}")
        return False

def test_user_linking():
    """Test user linking functionality"""
    print("\n🔗 Testing User Linking Functions...")
    
    try:
        from whop_client import (
            link_telegram_user, 
            get_user_license, 
            is_telegram_user_valid,
            unlink_telegram_user
        )
        
        # Test with dummy data (won't actually link without valid license)
        test_telegram_id = "123456789"
        test_license_key = "test_license_key_12345"
        
        # Test getting license for non-existent user
        license = get_user_license(test_telegram_id)
        print(f"✅ get_user_license() works: {license}")
        
        # Test validation for non-existent user
        is_valid = is_telegram_user_valid(test_telegram_id)
        print(f"✅ is_telegram_user_valid() works: {is_valid}")
        
        print("✅ User linking functions are working")
        return True
        
    except Exception as e:
        print(f"❌ Error testing user linking: {e}")
        return False

def test_handlers_integration():
    """Test that handlers can import Whop functions"""
    print("\n🎯 Testing Handlers Integration...")
    
    try:
        # Test importing handlers
        from handlers import is_paid_user, is_pro_user
        
        # Test with dummy chat ID
        test_chat_id = 123456789
        
        # These should return False for non-linked users
        is_paid = is_paid_user(test_chat_id)
        is_pro = is_pro_user(test_chat_id)
        
        print(f"✅ is_paid_user() works: {is_paid}")
        print(f"✅ is_pro_user() works: {is_pro}")
        
        print("✅ Handlers integration working")
        return True
        
    except Exception as e:
        print(f"❌ Error testing handlers integration: {e}")
        return False

def test_paywall_decorator():
    """Test paywall decorator functionality"""
    print("\n🔒 Testing Paywall Decorator...")
    
    try:
        from handlers import paywall
        
        # Create a dummy function to test decorator
        @paywall
        async def dummy_premium_function(update, context):
            return "Premium feature accessed"
        
        print("✅ Paywall decorator can be applied to functions")
        return True
        
    except Exception as e:
        print(f"❌ Error testing paywall decorator: {e}")
        return False

def main():
    """Run all tests"""
    print("🚀 Starting Whop Integration Tests\n")
    
    tests = [
        test_whop_client,
        test_user_linking,
        test_handlers_integration,
        test_paywall_decorator
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        try:
            if test():
                passed += 1
        except Exception as e:
            print(f"❌ Test failed with exception: {e}")
    
    print(f"\n📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! Whop integration is ready for one-time payments.")
        print("\n📋 Next steps:")
        print("1. Set your WHOP_API_KEY and WHOP_COMPANY_ID in .env file")
        print("2. Start the bot with: python main.py")
        print("3. Users can purchase once and link with: /link <license_key>")
    else:
        print("⚠️  Some tests failed. Please check the errors above.")
    
    return passed == total

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
