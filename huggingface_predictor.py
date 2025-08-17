"""
Hugging Face Integration for AI Betting Assistant Bot
Replaces OpenAI functionality with local Hugging Face models
"""

import os
import json
import re
from typing import Dict, Optional, List
import requests
from transformers import AutoTokenizer, AutoModelForCausalLM, pipeline
import torch

class HuggingFacePredictor:
    """Hugging Face-based prediction system for sports betting"""
    
    def __init__(self, config: Dict = None):
        self.config = config or {}
        self.model_name = self.config.get('huggingface_model', 'microsoft/DialoGPT-medium')
        self.api_token = self.config.get('huggingface_api_token')
        self.use_local = self.config.get('use_local_models', True)
        
        # Initialize models
        self.tokenizer = None
        self.model = None
        self.text_generator = None
        
        if self.use_local:
            self._load_local_model()
        else:
            self._setup_api_client()
    
    def _load_local_model(self):
        """Load local Hugging Face model"""
        try:
            print(f"Loading local model: {self.model_name}")
            self.tokenizer = AutoTokenizer.from_pretrained(self.model_name)
            self.model = AutoModelForCausalLM.from_pretrained(
                self.model_name,
                torch_dtype=torch.float16 if torch.cuda.is_available() else torch.float32,
                device_map="auto" if torch.cuda.is_available() else None
            )
            
            # Add padding token if not present
            if self.tokenizer.pad_token is None:
                self.tokenizer.pad_token = self.tokenizer.eos_token
            
            self.text_generator = pipeline(
                "text-generation",
                model=self.model,
                tokenizer=self.tokenizer,
                device=0 if torch.cuda.is_available() else -1
            )
            print("✅ Local Hugging Face model loaded successfully")
            
        except Exception as e:
            print(f"❌ Error loading local model: {e}")
            print("Falling back to heuristic predictions (no API needed)")
            self.use_local = False
            self._setup_heuristic_fallback()
    
    def _setup_api_client(self):
        """Setup API client for Hugging Face Inference API"""
        if not self.api_token:
            print("⚠️ No Hugging Face API token provided. Using heuristic predictions.")
            self._setup_heuristic_fallback()
            return
        
        self.api_url = f"https://api-inference.huggingface.co/models/{self.model_name}"
        self.headers = {"Authorization": f"Bearer {self.api_token}"}
        print("✅ Hugging Face API client configured")
    
    def _setup_heuristic_fallback(self):
        """Setup heuristic fallback system (no API needed)"""
        print("✅ Heuristic prediction system configured (no API required)")
        self.use_heuristic = True
    
    def predict_match(self, match_data: Dict) -> Optional[Dict]:
        """Predict match outcome using Hugging Face model"""
        try:
            prompt = self._create_prediction_prompt(match_data)
            
            if self.use_local and self.text_generator:
                return self._predict_local(prompt, match_data)
            elif self.api_token and hasattr(self, 'api_url'):
                return self._predict_api(prompt, match_data)
            else:
                return self._create_enhanced_fallback_prediction(match_data)
                
        except Exception as e:
            print(f"Error in Hugging Face prediction: {e}")
            return self._create_enhanced_fallback_prediction(match_data)
    
    def _predict_local(self, prompt: str, match_data: Dict) -> Optional[Dict]:
        """Generate prediction using local model"""
        try:
            # Generate text with the model
            outputs = self.text_generator(
                prompt,
                max_length=len(self.tokenizer.encode(prompt)) + 200,
                num_return_sequences=1,
                temperature=0.7,
                do_sample=True,
                pad_token_id=self.tokenizer.eos_token_id
            )
            
            generated_text = outputs[0]['generated_text']
            prediction_text = generated_text[len(prompt):].strip()
            
            return self._parse_prediction(prediction_text, match_data)
            
        except Exception as e:
            print(f"Local prediction error: {e}")
            return None
    
    def _predict_api(self, prompt: str, match_data: Dict) -> Optional[Dict]:
        """Generate prediction using Hugging Face API"""
        try:
            response = requests.post(
                self.api_url,
                headers=self.headers,
                json={"inputs": prompt, "parameters": {"max_length": 200, "temperature": 0.7}}
            )
            
            if response.status_code == 200:
                result = response.json()
                if isinstance(result, list) and len(result) > 0:
                    prediction_text = result[0].get('generated_text', '')
                    # Remove the prompt from the response
                    prediction_text = prediction_text[len(prompt):].strip()
                    return self._parse_prediction(prediction_text, match_data)
            
        except Exception as e:
            print(f"API prediction error: {e}")
        
        return None
    
    def _create_prediction_prompt(self, match_data: Dict) -> str:
        """Create a prompt for match prediction"""
        home_team = match_data.get('home_team', 'Team A')
        away_team = match_data.get('away_team', 'Team B')
        sport = match_data.get('sport', 'football')
        
        home_odds = match_data.get('odds', {}).get('home', 2.0)
        draw_odds = match_data.get('odds', {}).get('draw', 3.0)
        away_odds = match_data.get('odds', {}).get('away', 2.0)
        
        prompt = f"""Match Analysis: {home_team} vs {away_team} ({sport})
Odds: Home {home_odds}, Draw {draw_odds}, Away {away_odds}

Based on the odds and match context, provide a prediction:
- Predicted outcome (Home/Draw/Away)
- Confidence level (0-100%)
- Reasoning
- Recommended bet type

Prediction:"""
        
        return prompt
    
    def _parse_prediction(self, prediction_text: str, match_data: Dict) -> Dict:
        """Parse the model's prediction response"""
        try:
            # Extract confidence from text
            confidence_match = re.search(r'(\d+)%', prediction_text)
            confidence = float(confidence_match.group(1)) / 100 if confidence_match else 0.6
            
            # Determine outcome
            outcome = 'home'
            if 'away' in prediction_text.lower():
                outcome = 'away'
            elif 'draw' in prediction_text.lower():
                outcome = 'draw'
            
            return {
                'outcome': outcome,
                'confidence': confidence,
                'reasoning': prediction_text,
                'source': 'Hugging Face',
                'model': self.model_name,
                'match_data': match_data
            }
            
        except Exception as e:
            print(f"Error parsing prediction: {e}")
            return self._create_fallback_prediction(match_data)
    
    def _create_enhanced_fallback_prediction(self, match_data: Dict) -> Dict:
        """Create an enhanced fallback prediction (no API needed)"""
        home_team = match_data.get('home_team', 'Team A')
        away_team = match_data.get('away_team', 'Team B')
        sport = match_data.get('sport', 'football')
        odds = match_data.get('odds', {})
        
        home_odds = odds.get('home', 2.0)
        away_odds = odds.get('away', 2.0)
        draw_odds = odds.get('draw', 3.0)
        
        # Enhanced heuristic analysis
        confidence, outcome, reasoning = self._analyze_match_heuristic(
            home_team, away_team, sport, home_odds, away_odds, draw_odds
        )
        
        return {
            'outcome': outcome,
            'confidence': confidence,
            'reasoning': reasoning,
            'source': 'Enhanced Heuristic',
            'model': 'advanced_odds_analysis',
            'match_data': match_data
        }
    
    def _analyze_match_heuristic(self, home_team, away_team, sport, home_odds, away_odds, draw_odds):
        """Advanced heuristic analysis without requiring AI models"""
        
        # Calculate implied probabilities
        home_prob = 1 / home_odds if home_odds > 0 else 0.5
        away_prob = 1 / away_odds if away_odds > 0 else 0.5
        draw_prob = 1 / draw_odds if draw_odds > 0 else 0.33
        
        # Normalize probabilities
        total_prob = home_prob + away_prob + draw_prob
        home_prob /= total_prob
        away_prob /= total_prob
        draw_prob /= total_prob
        
        # Determine outcome and confidence
        if home_prob > away_prob and home_prob > draw_prob:
            outcome = 'home'
            confidence = min(home_prob * 1.2, 0.95)  # Boost confidence slightly
            reasoning = f"Home team ({home_team}) has the best odds at {home_odds:.2f}, suggesting a {confidence:.1%} chance of winning based on market analysis."
        elif away_prob > home_prob and away_prob > draw_prob:
            outcome = 'away'
            confidence = min(away_prob * 1.2, 0.95)
            reasoning = f"Away team ({away_team}) has the best odds at {away_odds:.2f}, suggesting a {confidence:.1%} chance of winning based on market analysis."
        else:
            outcome = 'draw'
            confidence = min(draw_prob * 1.2, 0.95)
            reasoning = f"Draw odds of {draw_odds:.2f} suggest a {confidence:.1%} chance of a tie, with both teams having similar odds."
        
        # Add sport-specific analysis
        if sport == 'soccer':
            reasoning += " Soccer typically has more draws than other sports."
        elif sport.startswith('basketball'):
            reasoning += " Basketball games rarely end in draws."
        elif sport.startswith('americanfootball'):
            reasoning += " American football games cannot end in draws during regular play."
        
        # Add odds-based insights
        if abs(home_odds - away_odds) < 0.3:
            reasoning += " The close odds suggest this is a competitive match."
        elif home_odds < 1.5:
            reasoning += " The home team is heavily favored."
        elif away_odds < 1.5:
            reasoning += " The away team is heavily favored."
        
        return confidence, outcome, reasoning
    
    def get_model_status(self) -> Dict:
        """Get status of the Hugging Face model"""
        return {
            'model_name': self.model_name,
            'use_local': self.use_local,
            'api_configured': bool(self.api_token),
            'local_model_loaded': bool(self.text_generator),
            'cuda_available': torch.cuda.is_available()
        }

# Global predictor instance
huggingface_predictor = None

def get_huggingface_predictor() -> HuggingFacePredictor:
    """Get or create global Hugging Face predictor instance"""
    global huggingface_predictor
    
    if huggingface_predictor is None:
        config = {
            'huggingface_model': os.getenv('HUGGINGFACE_MODEL', 'microsoft/DialoGPT-medium'),
            'huggingface_api_token': os.getenv('HUGGINGFACE_API_TOKEN'),
            'use_local_models': os.getenv('USE_LOCAL_MODELS', 'true').lower() == 'true'
        }
        huggingface_predictor = HuggingFacePredictor(config)
    
    return huggingface_predictor 