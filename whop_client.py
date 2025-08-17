import os
import json
import requests
import logging
from typing import Optional, Dict, Any

logger = logging.getLogger(__name__)

class WhopClient:
    """Client for interacting with Whop API for user validation and subscription checking."""
    
    def __init__(self):
        self.api_key = os.getenv('WHOP_API_KEY')
        self.app_id = os.getenv('WHOP_APP_ID')
        self.agent_user_id = os.getenv('WHOP_AGENT_USER_ID')
        self.company_id = os.getenv('WHOP_COMPANY_ID')
        self.base_url = "https://api.whop.com/api/v2"
        
        if not self.api_key:
            raise ValueError("WHOP_API_KEY environment variable is required")
        if not self.company_id:
            raise ValueError("WHOP_COMPANY_ID environment variable is required")
    
    def _get_headers(self) -> Dict[str, str]:
        """Get headers for Whop API requests."""
        return {
            'Authorization': f'Bearer {self.api_key}',
            'Content-Type': 'application/json'
        }
    
    def validate_license(self, license_key: str, metadata: Optional[Dict[str, Any]] = None) -> Optional[Dict[str, Any]]:
        """
        Validate a Whop license key.
        
        Args:
            license_key: The license key to validate
            metadata: Optional metadata to send with validation
            
        Returns:
            Dict containing membership information if valid, None if invalid
        """
        try:
            url = f"{self.base_url}/memberships/{license_key}/validate_license"
            payload = {"metadata": metadata or {}}
            
            response = requests.post(
                url,
                headers=self._get_headers(),
                json=payload,
                timeout=10
            )
            
            if response.status_code == 200:
                data = response.json()
                logger.info(f"License validation successful for key: {license_key[:8]}...")
                return data
            elif response.status_code == 404:
                logger.warning(f"License key not found: {license_key[:8]}...")
                return None
            else:
                logger.error(f"License validation failed: {response.status_code} - {response.text}")
                return None
                
        except requests.exceptions.RequestException as e:
            logger.error(f"Network error during license validation: {e}")
            return None
        except Exception as e:
            logger.error(f"Unexpected error during license validation: {e}")
            return None
    
    def is_valid_subscription(self, license_key: str) -> bool:
        """
        Check if a license key has a valid purchase (one-time payment or active subscription).
        
        Args:
            license_key: The license key to check
            
        Returns:
            True if license is valid (one-time payment or active subscription), False otherwise
        """
        membership = self.validate_license(license_key)
        if not membership:
            return False
        
        # Check if membership is valid
        is_valid = membership.get('valid', False)
        status = membership.get('status', '')
        
        # Valid statuses for one-time payments and subscriptions
        # 'completed' is typically used for one-time payments
        # 'active', 'trialing', 'past_due' are for subscriptions
        valid_statuses = ['active', 'trialing', 'past_due', 'completed']
        
        return is_valid and status in valid_statuses
    
    def get_user_info(self, license_key: str) -> Optional[Dict[str, Any]]:
        """
        Get user information from a license key.
        
        Args:
            license_key: The license key to get user info for
            
        Returns:
            Dict containing user information if valid, None if invalid
        """
        membership = self.validate_license(license_key)
        if not membership:
            return None
        
        return {
            'user_id': membership.get('user'),
            'email': membership.get('email'),
            'telegram_account_id': membership.get('telegram_account_id'),
            'discord': membership.get('discord'),
            'status': membership.get('status'),
            'valid': membership.get('valid'),
            'expires_at': membership.get('expires_at'),
            'plan': membership.get('plan'),
            'product': membership.get('product'),
            'company_id': self.company_id,
            'app_id': self.app_id
        }

# User linking storage
USER_LINKS_FILE = 'user_links.json'

def load_user_links() -> Dict[str, str]:
    """Load user links from file."""
    try:
        with open(USER_LINKS_FILE, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return {}
    except Exception as e:
        logger.error(f"Error loading user links: {e}")
        return {}

def save_user_links(links: Dict[str, str]) -> None:
    """Save user links to file."""
    try:
        with open(USER_LINKS_FILE, 'w') as f:
            json.dump(links, f, indent=2)
    except Exception as e:
        logger.error(f"Error saving user links: {e}")

def link_telegram_user(telegram_id: str, license_key: str) -> bool:
    """
    Link a Telegram user ID to a Whop license key.
    
    Args:
        telegram_id: Telegram user ID
        license_key: Whop license key
        
    Returns:
        True if linking was successful, False otherwise
    """
    client = WhopClient()
    
    # Validate the license key first
    if not client.is_valid_subscription(license_key):
        logger.warning(f"Invalid license key provided for linking: {license_key[:8]}...")
        return False
    
    # Load existing links
    links = load_user_links()
    
    # Check if license key is already linked to another user
    for existing_telegram_id, existing_license in links.items():
        if existing_license == license_key and existing_telegram_id != telegram_id:
            logger.warning(f"License key already linked to another user: {license_key[:8]}...")
            return False
    
    # Link the user
    links[telegram_id] = license_key
    save_user_links(links)
    
    logger.info(f"Successfully linked Telegram user {telegram_id} to license {license_key[:8]}...")
    return True

def get_user_license(telegram_id: str) -> Optional[str]:
    """
    Get the license key for a Telegram user.
    
    Args:
        telegram_id: Telegram user ID
        
    Returns:
        License key if found, None otherwise
    """
    links = load_user_links()
    return links.get(telegram_id)

def is_telegram_user_valid(telegram_id: str) -> bool:
    """
    Check if a Telegram user has a valid Whop subscription.
    
    Args:
        telegram_id: Telegram user ID
        
    Returns:
        True if user has valid subscription, False otherwise
    """
    license_key = get_user_license(telegram_id)
    if not license_key:
        return False
    
    client = WhopClient()
    return client.is_valid_subscription(license_key)

def unlink_telegram_user(telegram_id: str) -> bool:
    """
    Unlink a Telegram user from their license key.
    
    Args:
        telegram_id: Telegram user ID
        
    Returns:
        True if unlinking was successful, False if user wasn't linked
    """
    links = load_user_links()
    
    if telegram_id in links:
        del links[telegram_id]
        save_user_links(links)
        logger.info(f"Successfully unlinked Telegram user {telegram_id}")
        return True
    
    return False
