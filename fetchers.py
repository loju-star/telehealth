"""
Simplified Fetchers for FREE AI Betting Assistant Bot
Provides odds and horse racing data with fallback implementations
"""

import os
import json
import requests
from typing import Dict, List, Optional
from datetime import datetime, timedelta
from api_config import odds_api, horse_api, cache_manager

# ============================================================================
# SUPPORTED SPORTS CONFIGURATION
# ============================================================================

SUPPORTED_SPORTS = {
    'soccer': {
        'name': 'Football/Soccer',
        'markets': ['h2h', 'totals', 'spreads'],
        'regions': ['eu', 'us', 'uk', 'au']
    },
    'basketball_nba': {
        'name': 'NBA Basketball',
        'markets': ['h2h', 'totals', 'spreads'],
        'regions': ['us', 'eu', 'uk', 'au']
    },
    'basketball_ncaab': {
        'name': 'College Basketball',
        'markets': ['h2h', 'totals', 'spreads'],
        'regions': ['us']
    },
    'americanfootball_nfl': {
        'name': 'NFL Football',
        'markets': ['h2h', 'totals', 'spreads'],
        'regions': ['us', 'eu', 'uk', 'au']
    },
    'americanfootball_ncaaf': {
        'name': 'College Football',
        'markets': ['h2h', 'totals', 'spreads'],
        'regions': ['us']
    },
    'baseball_mlb': {
        'name': 'MLB Baseball',
        'markets': ['h2h', 'totals', 'runline'],
        'regions': ['us', 'eu', 'uk', 'au']
    },
    'tennis': {
        'name': 'Tennis',
        'markets': ['h2h', 'totals'],
        'regions': ['eu', 'us', 'uk', 'au']
    },
    'icehockey_nhl': {
        'name': 'NHL Hockey',
        'markets': ['h2h', 'totals'],
        'regions': ['us', 'eu', 'uk', 'au']
    },
    'rugby_union': {
        'name': 'Rugby Union',
        'markets': ['h2h', 'totals'],
        'regions': ['eu', 'uk', 'au']
    },
    'cricket_test_match': {
        'name': 'Cricket Test',
        'markets': ['h2h', 'totals'],
        'regions': ['uk', 'au', 'in']
    },
    'mma_mixed_martial_arts': {
        'name': 'MMA',
        'markets': ['h2h'],
        'regions': ['us', 'eu', 'uk', 'au']
    },
    'boxing': {
        'name': 'Boxing',
        'markets': ['h2h'],
        'regions': ['us', 'eu', 'uk', 'au']
    },
    'golf_pga_championship': {
        'name': 'PGA Golf',
        'markets': ['h2h', 'winner'],
        'regions': ['us', 'eu', 'uk', 'au']
    },
    'f1': {
        'name': 'Formula 1',
        'markets': ['h2h', 'winner'],
        'regions': ['eu', 'us', 'uk', 'au']
    },
    'darts': {
        'name': 'Darts',
        'markets': ['h2h', 'totals'],
        'regions': ['uk', 'eu', 'au']
    },
    'horseracing': {
        'name': 'Horse Racing',
        'markets': ['win', 'place', 'show'],
        'regions': ['uk', 'us', 'au', 'eu']
    }
}

# ============================================================================
# ODDS FETCHING FUNCTIONS
# ============================================================================

def fetch_odds_for_sport(sport_key: str, regions: List[str] = ['eu'], markets: List[str] = ['h2h']) -> List[Dict]:
    """
    Fetch odds for a specific sport with caching and fallback
    
    Args:
        sport_key: Sport identifier (e.g., 'soccer', 'basketball_nba')
        regions: List of regions to fetch from
        markets: List of markets to fetch (e.g., 'h2h', 'totals')
    
    Returns:
        List of match data with odds
    """
    # Check cache first
    cache_key = f"odds:{sport_key}:{','.join(regions)}:{','.join(markets)}"
    cached_data = cache_manager.get(cache_key)
    
    if cached_data:
        try:
            return json.loads(cached_data)
        except Exception:
            pass
    
    # Fetch fresh data
    odds_data = odds_api.fetch_odds_for_sport(sport_key, regions, markets)
    
    # Cache the result
    if odds_data:
        cache_manager.set(cache_key, json.dumps(odds_data), ttl=300)  # 5 minutes
    
    return odds_data

def get_available_sports() -> List[Dict]:
    """
    Get list of available sports
    
    Returns:
        List of sport configurations
    """
    return [
        {
            'key': key,
            'name': config['name'],
            'markets': config['markets'],
            'regions': config['regions']
        }
        for key, config in SUPPORTED_SPORTS.items()
    ]

def get_sport_info(sport_key: str) -> Optional[Dict]:
    """
    Get information about a specific sport
    
    Args:
        sport_key: Sport identifier
    
    Returns:
        Sport configuration or None if not found
    """
    if sport_key in SUPPORTED_SPORTS:
        return {
            'key': sport_key,
            'name': SUPPORTED_SPORTS[sport_key]['name'],
            'markets': SUPPORTED_SPORTS[sport_key]['markets'],
            'regions': SUPPORTED_SPORTS[sport_key]['regions']
        }
    return None

# ============================================================================
# HORSE RACING FUNCTIONS
# ============================================================================

def scrape_betturtle_horse_stats(horse_name: str) -> Optional[Dict]:
    """
    Get horse racing statistics
    
    Args:
        horse_name: Name of the horse
    
    Returns:
        Dictionary with horse statistics or None if not found
    """
    # Check cache first
    cache_key = f"horse:{horse_name.lower()}"
    cached_data = cache_manager.get(cache_key)
    
    if cached_data:
        try:
            return json.loads(cached_data)
        except Exception:
            pass
    
    # Fetch fresh data
    horse_stats = horse_api.scrape_horse_stats(horse_name)
    
    # Cache the result
    if horse_stats:
        cache_manager.set(cache_key, json.dumps(horse_stats), ttl=3600)  # 1 hour
    
    return horse_stats

# ============================================================================
# UTILITY FUNCTIONS
# ============================================================================

def validate_sport_key(sport_key: str) -> bool:
    """
    Validate if a sport key is supported
    
    Args:
        sport_key: Sport identifier to validate
    
    Returns:
        True if supported, False otherwise
    """
    return sport_key in SUPPORTED_SPORTS

def get_sport_names() -> List[str]:
    """
    Get list of supported sport names
    
    Returns:
        List of sport names
    """
    return [config['name'] for config in SUPPORTED_SPORTS.values()]

def get_sport_keys() -> List[str]:
    """
    Get list of supported sport keys
    
    Returns:
        List of sport keys
    """
    return list(SUPPORTED_SPORTS.keys())

def format_odds_for_display(odds: Dict) -> str:
    """
    Format odds for display in bot messages
    
    Args:
        odds: Dictionary with odds data
    
    Returns:
        Formatted string
    """
    if not odds:
        return "Odds not available"
    
    parts = []
    if 'home' in odds:
        parts.append(f"Home: {odds['home']}")
    if 'away' in odds:
        parts.append(f"Away: {odds['away']}")
    if 'draw' in odds:
        parts.append(f"Draw: {odds['draw']}")
    
    return " | ".join(parts)

def format_match_for_display(match: Dict) -> str:
    """
    Format match data for display in bot messages
    
    Args:
        match: Dictionary with match data
    
    Returns:
        Formatted string
    """
    home_team = match.get('home_team', 'Unknown')
    away_team = match.get('away_team', 'Unknown')
    odds_str = format_odds_for_display(match.get('odds', {}))
    
    return f"{home_team} vs {away_team} - {odds_str}"

# ============================================================================
# MOCK DATA GENERATION (for testing)
# ============================================================================

def generate_mock_odds(sport_key: str, count: int = 5) -> List[Dict]:
    """
    Generate mock odds data for testing
    
    Args:
        sport_key: Sport identifier
        count: Number of matches to generate
    
    Returns:
        List of mock match data
    """
    mock_matches = []
    
    # Sample team names for different sports
    team_samples = {
        'soccer': [
            ('Manchester United', 'Liverpool'),
            ('Arsenal', 'Chelsea'),
            ('Barcelona', 'Real Madrid'),
            ('Bayern Munich', 'Borussia Dortmund'),
            ('PSG', 'Marseille')
        ],
        'basketball_nba': [
            ('Lakers', 'Warriors'),
            ('Celtics', 'Heat'),
            ('Bulls', 'Knicks'),
            ('Spurs', 'Rockets'),
            ('Nets', '76ers')
        ],
        'americanfootball_nfl': [
            ('Patriots', 'Cowboys'),
            ('Packers', 'Bears'),
            ('Steelers', 'Ravens'),
            ('49ers', 'Seahawks'),
            ('Chiefs', 'Raiders')
        ]
    }
    
    teams = team_samples.get(sport_key, [('Team A', 'Team B')])
    
    for i in range(min(count, len(teams))):
        home_team, away_team = teams[i]
        
        # Generate realistic odds
        home_odds = round(1.5 + (i * 0.3), 2)
        away_odds = round(2.0 + (i * 0.2), 2)
        
        odds = {'home': home_odds, 'away': away_odds}
        
        # Add draw for soccer
        if sport_key == 'soccer':
            odds['draw'] = round(3.0 + (i * 0.1), 2)
        
        mock_matches.append({
            'home_team': home_team,
            'away_team': away_team,
            'odds': odds,
            'time': (datetime.now() + timedelta(hours=i+1)).isoformat(),
            'sport_key': sport_key,
            'id': f"mock_{sport_key}_{i}"
        })
    
    return mock_matches

# ============================================================================
# EXPORT FUNCTIONS
# ============================================================================

__all__ = [
    'fetch_odds_for_sport',
    'scrape_betturtle_horse_stats',
    'SUPPORTED_SPORTS',
    'get_available_sports',
    'get_sport_info',
    'validate_sport_key',
    'get_sport_names',
    'get_sport_keys',
    'format_odds_for_display',
    'format_match_for_display',
    'generate_mock_odds'
] 