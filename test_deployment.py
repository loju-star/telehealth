#!/usr/bin/env python3
"""
Test script to verify bot_free is ready for AWS deployment
"""

import os
import sys
import importlib

def test_imports():
    """Test if all required modules can be imported"""
    print("🔍 Testing imports...")
    
    required_modules = [
        'telegram',
        'pandas',
        'requests',
        'transformers',
        'torch',
        'redis',
        'psutil'
    ]
    
    for module in required_modules:
        try:
            importlib.import_module(module)
            print(f"✅ {module}")
        except ImportError as e:
            print(f"❌ {module}: {e}")
            return False
    
    return True

def test_local_imports():
    """Test if local modules can be imported"""
    print("\n🔍 Testing local imports...")
    
    local_modules = [
        'handlers',
        'fetchers',
        'api_config',
        'huggingface_predictor'
    ]
    
    for module in local_modules:
        try:
            importlib.import_module(module)
            print(f"✅ {module}")
        except ImportError as e:
            print(f"❌ {module}: {e}")
            return False
    
    return True

def test_environment():
    """Test environment variables"""
    print("\n🔍 Testing environment variables...")
    
    # Check Telegram token
    telegram_token = os.getenv('TELEGRAM_BOT_TOKEN')
    if telegram_token:
        print(f"✅ TELEGRAM_BOT_TOKEN: {telegram_token[:10]}...")
    else:
        print("❌ TELEGRAM_BOT_TOKEN not set")
        return False
    
    # Check optional tokens
    optional_tokens = [
        'HUGGINGFACE_API_TOKEN',
        'ODDS_API_KEY',
        'REDIS_URL'
    ]
    
    for token in optional_tokens:
        value = os.getenv(token)
        if value:
            print(f"✅ {token}: {value[:10]}...")
        else:
            print(f"⚠️ {token}: Not set (optional)")
    
    return True

def test_configuration():
    """Test configuration loading"""
    print("\n🔍 Testing configuration...")
    
    try:
        from api_config import api_config
        print("✅ API config loaded")
        
        # Test mock data
        if hasattr(api_config, 'mock_odds_data'):
            print("✅ Mock odds data available")
        else:
            print("❌ Mock odds data missing")
            return False
            
        if hasattr(api_config, 'mock_horse_data'):
            print("✅ Mock horse data available")
        else:
            print("❌ Mock horse data missing")
            return False
            
    except Exception as e:
        print(f"❌ Configuration error: {e}")
        return False
    
    return True

def test_predictor():
    """Test Hugging Face predictor"""
    print("\n🔍 Testing predictor...")
    
    try:
        from huggingface_predictor import get_huggingface_predictor
        predictor = get_huggingface_predictor()
        
        status = predictor.get_model_status()
        print(f"✅ Predictor status: {status}")
        
        # Test fallback prediction
        test_data = {
            'home_team': 'Test Team A',
            'away_team': 'Test Team B',
            'sport': 'soccer',
            'odds': {'home': 2.0, 'away': 2.0, 'draw': 3.0}
        }
        
        prediction = predictor.predict_match(test_data)
        if prediction:
            print(f"✅ Test prediction: {prediction['outcome']} ({prediction['confidence']:.1%})")
        else:
            print("❌ Test prediction failed")
            return False
            
    except Exception as e:
        print(f"❌ Predictor error: {e}")
        return False
    
    return True

def main():
    """Run all tests"""
    print("🚀 Testing bot_free deployment readiness...\n")
    
    tests = [
        test_imports,
        test_local_imports,
        test_environment,
        test_configuration,
        test_predictor
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        try:
            if test():
                passed += 1
            else:
                print(f"❌ Test failed: {test.__name__}")
        except Exception as e:
            print(f"❌ Test error: {test.__name__} - {e}")
    
    print(f"\n📊 Test Results: {passed}/{total} passed")
    
    if passed == total:
        print("🎉 All tests passed! Bot is ready for AWS deployment.")
        return True
    else:
        print("❌ Some tests failed. Please fix issues before deployment.")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1) 