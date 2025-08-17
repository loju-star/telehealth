"""
API Configuration for FREE AI Betting Assistant Bot
Handles all external API integrations and fallback implementations
"""

import os
import json
import requests
import random
from typing import Dict, List, Optional
from datetime import datetime, timedelta

# ============================================================================
# API CONFIGURATION
# ============================================================================

class APIConfig:
    """Centralized API configuration for the bot"""
    
    def __init__(self):
        self.load_environment_variables()
        self.setup_fallbacks()
    
    def load_environment_variables(self):
        """Load all required environment variables"""
        # Telegram Bot (Required)
        self.telegram_bot_token = os.getenv('TELEGRAM_BOT_TOKEN')
        if not self.telegram_bot_token:
            raise ValueError("TELEGRAM_BOT_TOKEN is required")
        
        # Hugging Face (Optional - for API fallback)
        self.huggingface_api_token = os.getenv('HUGGINGFACE_API_TOKEN', '')
        self.huggingface_model = os.getenv('HUGGINGFACE_MODEL', 'microsoft/DialoGPT-medium')
        self.use_local_models = os.getenv('USE_LOCAL_MODELS', 'true').lower() == 'true'
        
        # Odds API (Optional - for live odds)
        self.odds_api_key = os.getenv('ODDS_API_KEY', '')
        self.odds_api_base_url = os.getenv('ODDS_API_BASE_URL', 'https://api.the-odds-api.com/v4')
        
        # Redis (Optional - for caching)
        self.redis_url = os.getenv('REDIS_URL', 'redis://localhost:6379/0')
        
        # Debug mode
        self.debug = os.getenv('DEBUG', 'false').lower() == 'true'
    
    def setup_fallbacks(self):
        """Setup fallback data and configurations"""
        self.mock_odds_data = self._create_mock_odds_data()
        self.mock_horse_data = self._create_mock_horse_data()
    
    def _create_mock_odds_data(self) -> Dict:
        """Create mock odds data for fallback"""
        return {
            'soccer': [
                {
                    'home_team': 'Manchester United',
                    'away_team': 'Liverpool',
                    'odds': {'home': 2.5, 'draw': 3.2, 'away': 2.8},
                    'time': (datetime.now() + timedelta(hours=2)).isoformat()
                },
                {
                    'home_team': 'Arsenal',
                    'away_team': 'Chelsea',
                    'odds': {'home': 2.1, 'draw': 3.0, 'away': 3.5},
                    'time': (datetime.now() + timedelta(hours=4)).isoformat()
                }
            ],
            'basketball_nba': [
                {
                    'home_team': 'Lakers',
                    'away_team': 'Warriors',
                    'odds': {'home': 2.3, 'away': 1.8},
                    'time': (datetime.now() + timedelta(hours=3)).isoformat()
                },
                {
                    'home_team': 'Celtics',
                    'away_team': 'Heat',
                    'odds': {'home': 1.9, 'away': 2.1},
                    'time': (datetime.now() + timedelta(hours=5)).isoformat()
                }
            ],
            'americanfootball_nfl': [
                {
                    'home_team': 'Patriots',
                    'away_team': 'Cowboys',
                    'odds': {'home': 2.0, 'away': 2.0},
                    'time': (datetime.now() + timedelta(hours=6)).isoformat()
                }
            ]
        }
    
    def _create_mock_horse_data(self) -> Dict:
        """Create mock horse racing data"""
        return {
            'Secretariat': {
                'win_rate': '75%',
                'average_speed': '45.2 mph',
                'recent_form': '1-1-2-1-1',
                'track_record': '1:59.40',
                'jockey': 'Ron Turcotte',
                'trainer': 'Lucien Laurin'
            },
            'Man o War': {
                'win_rate': '80%',
                'average_speed': '44.8 mph',
                'recent_form': '1-1-1-1-2',
                'track_record': '2:01.20',
                'jockey': 'Johnny Loftus',
                'trainer': 'Louis Feustel'
            },
            'Seattle Slew': {
                'win_rate': '70%',
                'average_speed': '43.9 mph',
                'recent_form': '1-2-1-1-1',
                'track_record': '2:02.40',
                'jockey': 'Jean Cruguet',
                'trainer': 'William Turner Jr.'
            }
        }

# ============================================================================
# ODDS API INTEGRATION
# ============================================================================

class OddsAPI:
    """Handles odds fetching with fallback to mock data"""
    
    def __init__(self, config: APIConfig):
        self.config = config
        self.cache = {}
        self.cache_ttl = 300  # 5 minutes
    
    def fetch_odds_for_sport(self, sport_key: str, regions: List[str] = ['eu'], markets: List[str] = ['h2h']) -> List[Dict]:
        """Fetch odds for a specific sport with fallback"""
        
        # Try real API first if configured
        if self.config.odds_api_key:
            try:
                return self._fetch_real_odds(sport_key, regions, markets)
            except Exception as e:
                if self.config.debug:
                    print(f"Real odds API failed: {e}, using fallback")
        
        # Fallback to mock data
        return self._get_mock_odds(sport_key)
    
    def _fetch_real_odds(self, sport_key: str, regions: List[str], markets: List[str]) -> List[Dict]:
        """Fetch real odds from The Odds API"""
        url = f"{self.config.odds_api_base_url}/sports/{sport_key}/odds"
        params = {
            'apiKey': self.config.odds_api_key,
            'regions': ','.join(regions),
            'markets': ','.join(markets),
            'oddsFormat': 'decimal'
        }
        
        response = requests.get(url, params=params, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            return self._transform_odds_data(data, sport_key)
        else:
            raise Exception(f"Odds API error: {response.status_code}")
    
    def _transform_odds_data(self, data: List[Dict], sport_key: str) -> List[Dict]:
        """Transform API response to standard format"""
        transformed = []
        
        for game in data:
            home_team = game.get('home_team', 'Unknown')
            away_team = game.get('away_team', 'Unknown')
            
            # Extract odds
            odds = self._extract_odds_from_game(game, sport_key)
            
            transformed.append({
                'home_team': home_team,
                'away_team': away_team,
                'odds': odds,
                'time': game.get('commence_time', 'TBD'),
                'sport_key': sport_key,
                'id': game.get('id', '')
            })
        
        return transformed
    
    def _extract_odds_from_game(self, game: Dict, sport_key: str) -> Dict:
        """Extract odds from game data"""
        default_odds = {'home': 2.0, 'away': 2.0}
        
        # Add draw for soccer
        if sport_key == 'soccer':
            default_odds['draw'] = 3.0
        
        try:
            if game.get('bookmakers'):
                bookmaker = game['bookmakers'][0]
                if bookmaker.get('markets'):
                    market = bookmaker['markets'][0]
                    if market.get('outcomes'):
                        for outcome in market['outcomes']:
                            name = outcome.get('name', '').strip()
                            price = float(outcome.get('price', 0))
                            
                            if name.lower() == 'draw':
                                default_odds['draw'] = price
                            elif name == game.get('home_team'):
                                default_odds['home'] = price
                            elif name == game.get('away_team'):
                                default_odds['away'] = price
        except Exception:
            pass
        
        return default_odds
    
    def _get_mock_odds(self, sport_key: str) -> List[Dict]:
        """Get mock odds data for fallback"""
        return self.config.mock_odds_data.get(sport_key, [])

# ============================================================================
# HORSE RACING API INTEGRATION
# ============================================================================

class HorseRacingAPI:
    """Handles horse racing data with fallback"""
    
    def __init__(self, config: APIConfig):
        self.config = config
    
    def scrape_horse_stats(self, horse_name: str) -> Optional[Dict]:
        """Get horse racing statistics with fallback"""
        
        # Try real scraping first
        try:
            return self._scrape_real_stats(horse_name)
        except Exception as e:
            if self.config.debug:
                print(f"Real horse stats failed: {e}, using fallback")
        
        # Fallback to mock data
        return self._get_mock_horse_stats(horse_name)
    
    def _scrape_real_stats(self, horse_name: str) -> Optional[Dict]:
        """Scrape real horse racing statistics"""
        # This would implement real web scraping
        # For now, return None to trigger fallback
        return None
    
    def _get_mock_horse_stats(self, horse_name: str) -> Optional[Dict]:
        """Get mock horse statistics"""
        return self.config.mock_horse_data.get(horse_name)

# ============================================================================
# REDIS CACHE INTEGRATION
# ============================================================================

class CacheManager:
    """Handles caching with Redis or in-memory fallback"""
    
    def __init__(self, config: APIConfig):
        self.config = config
        self.redis_client = None
        self.memory_cache = {}
        
        # Try to connect to Redis
        try:
            import redis
            self.redis_client = redis.StrictRedis.from_url(config.redis_url)
            self.redis_client.ping()  # Test connection
        except Exception as e:
            if config.debug:
                print(f"Redis connection failed: {e}, using memory cache")
    
    def get(self, key: str) -> Optional[str]:
        """Get value from cache"""
        try:
            if self.redis_client:
                value = self.redis_client.get(key)
                return value.decode('utf-8') if value else None
            else:
                return self.memory_cache.get(key)
        except Exception:
            return self.memory_cache.get(key)
    
    def set(self, key: str, value: str, ttl: int = 300) -> bool:
        """Set value in cache"""
        try:
            if self.redis_client:
                return self.redis_client.setex(key, ttl, value)
            else:
                self.memory_cache[key] = value
                return True
        except Exception:
            self.memory_cache[key] = value
            return True
    
    def delete(self, key: str) -> bool:
        """Delete value from cache"""
        try:
            if self.redis_client:
                return bool(self.redis_client.delete(key))
            else:
                return self.memory_cache.pop(key, None) is not None
        except Exception:
            return self.memory_cache.pop(key, None) is not None

# ============================================================================
# GLOBAL INSTANCES
# ============================================================================

# Create global instances
api_config = APIConfig()
odds_api = OddsAPI(api_config)
horse_api = HorseRacingAPI(api_config)
cache_manager = CacheManager(api_config)

# Export for use in other modules
__all__ = ['api_config', 'odds_api', 'horse_api', 'cache_manager'] 