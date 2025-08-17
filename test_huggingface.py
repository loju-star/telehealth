#!/usr/bin/env python3
"""
Test script for Hugging Face integration in the bot
"""

import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from bot.huggingface_predictor import get_huggingface_predictor

def test_huggingface_integration():
    """Test Hugging Face integration"""
    print("🧪 Testing Hugging Face Integration")
    
    try:
        # Get predictor instance
        predictor = get_huggingface_predictor()
        
        # Test model status
        status = predictor.get_model_status()
        print(f"\n📊 Model Status:")
        print(f"   Model: {status['model_name']}")
        print(f"   Use Local: {status['use_local']}")
        print(f"   API Configured: {status['api_configured']}")
        print(f"   Local Model Loaded: {status['local_model_loaded']}")
        print(f"   CUDA Available: {status['cuda_available']}")
        
        # Test prediction
        test_match = {
            'home_team': 'Manchester United',
            'away_team': 'Liverpool',
            'sport': 'football',
            'odds': {
                'home': 2.5,
                'draw': 3.2,
                'away': 2.8
            }
        }
        
        print(f"\n🤖 Testing prediction for {test_match['home_team']} vs {test_match['away_team']}...")
        
        prediction = predictor.predict_match(test_match)
        
        if prediction:
            print("✅ Prediction successful!")
            print(f"   Outcome: {prediction['outcome']}")
            print(f"   Confidence: {prediction['confidence']:.2f}")
            print(f"   Source: {prediction['source']}")
            print(f"   Model: {prediction['model']}")
            print(f"   Reasoning: {prediction['reasoning'][:100]}...")
        else:
            print("❌ Prediction failed")
        
        print("\n✅ Hugging Face integration test completed!")
        
    except Exception as e:
        print(f"❌ Error testing Hugging Face integration: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_huggingface_integration() 