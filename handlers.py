import sys
import os
import json
import threading
import time
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import pandas as pd
import joblib
from telegram import Update, Bot
from telegram.ext import ContextTypes
from fetchers import fetch_odds_for_sport, SUPPORTED_SPORTS, scrape_betturtle_horse_stats
from huggingface_predictor import get_huggingface_predictor
from whop_client import is_telegram_user_valid, link_telegram_user, get_user_license, unlink_telegram_user

import requests

# Whop integration for user validation

USER_PREFS_FILE = 'user_prefs.json'
ADMIN_CHAT_ID = 123456789  # TODO: Replace with your Telegram user ID

# --- Whop Integration Utilities ---
def is_pro_user(chat_id):
    """Check if user has valid Whop subscription"""
    return is_telegram_user_valid(str(chat_id))

def is_paid_user(chat_id):
    """Check if user has valid Whop subscription"""
    return is_telegram_user_valid(str(chat_id))

def add_paid_user(chat_id):
    """Whop users are validated via license keys, not added directly"""
    pass

# Defensive utility to get chat_id safely

def get_chat_id(update):
    if hasattr(update, 'effective_chat') and update.effective_chat:
        return update.effective_chat.id
    if hasattr(update, 'message') and update.message and update.message.chat:
        return update.message.chat.id
    return None

# Defensive utility to reply safely
async def safe_reply(update, text):
    if hasattr(update, 'message') and update.message:
        await update.message.reply_text(text)

def paywall(func):
    """Decorator to check Whop subscription before allowing access to premium features"""
    async def wrapper(update: Update, context: ContextTypes.DEFAULT_TYPE):
        chat_id = get_chat_id(update)
        if not chat_id:
            await safe_reply(update, "❌ Could not determine your chat ID. Please try again from a private chat.")
            return
        
        # Check if user has valid Whop subscription
        if not is_telegram_user_valid(str(chat_id)):
            await safe_reply(update, """🔒 Premium Feature - Whop Purchase Required

❌ You need a valid Whop license to use this feature.

💡 To get access:
1. Make a one-time purchase at your Whop store
2. Use /link <license_key> to connect your account
3. Start using premium features!

📞 Need help? Contact support for assistance.""")
            return
        
        return await func(update, context)
    return wrapper

async def pay(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await safe_reply(update, """💳 Payment & Access Info

🔒 This bot requires a one-time purchase through Whop.

💡 To get lifetime access:
1. Visit your Whop store
2. Make a one-time purchase
3. Use /link <license_key> to connect your account

📞 Need help finding your store? Contact support.

✅ Once linked, you'll have lifetime access to:
• AI-powered betting predictions
• Daily value bet notifications
• Sport and team preferences
• Horse racing statistics
• All premium features""")

async def unlock(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = get_chat_id(update)
    if not chat_id:
        await safe_reply(update, "❌ Could not determine your chat ID. Please try again from a private chat.")
        return
    
    if is_telegram_user_valid(str(chat_id)):
        await safe_reply(update, """✅ Your account is already unlocked!

🎯 You have lifetime access to all premium features:
• AI predictions
• Value bet recommendations
• Daily notifications
• All commands

💡 Use /valuebets to get started!""")
    else:
        await safe_reply(update, """🔒 Account Not Linked

❌ You need to link your Whop purchase first.

💡 To unlock premium features:
1. Make a one-time purchase from your Whop store
2. Use /link <license_key> to connect your account
3. All features will be unlocked automatically!

📞 Need help? Contact support.""")

# --- User Prefs and Notification Logic (unchanged) ---
def save_user_pref(chat_id, key, value):
    try:
        with open(USER_PREFS_FILE, 'r') as f:
            prefs = json.load(f)
    except FileNotFoundError:
        prefs = {}
    prefs.setdefault(str(chat_id), {})[key] = value
    with open(USER_PREFS_FILE, 'w') as f:
        json.dump(prefs, f)

def get_user_pref(chat_id, key, default=None):
    try:
        with open(USER_PREFS_FILE, 'r') as f:
            prefs = json.load(f)
        return prefs.get(str(chat_id), {}).get(key, default)
    except FileNotFoundError:
        return default

# Utility to load all user preferences

def load_all_user_prefs():
    try:
        with open(USER_PREFS_FILE, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return {}

# Utility to send a formatted value bet notification

def send_value_bet_notification(bot, chat_id, bet):
    outcome_text = bet.get('outcome', 'UNKNOWN').upper()
    confidence = int(bet['model_prob'] * 100)
    risk_level = 'Low' if bet['model_prob'] > 0.8 else 'Medium' if bet['model_prob'] > 0.6 else 'High'
    
    msg = (
        f"📅 Daily AI Bet Alert\n"
        f"🤖 Value Bet: {bet['home_team']} vs. {bet['away_team']}\n"
        f"📊 Prediction: {outcome_text}\n"
        f"🧠 Confidence: {confidence}%\n"
        f"💰 Risk Level: {risk_level}\n"
        f"📈 Odds: {bet['odds']}\n"
        f"💭 Reasoning: {bet.get('reasoning', 'AI analysis based on odds and match data')}"
    )
    bot.send_message(chat_id=chat_id, text=msg)

def send_daily_digest(bot, chat_id, bets):
    """Send a daily digest of all value bets found"""
    if not bets:
        return
    
    # Sort bets by confidence (highest first)
    bets.sort(key=lambda x: x['model_prob'], reverse=True)
    
    # Take top 5 bets for digest
    top_bets = bets[:5]
    
    # Create digest header
    header = f"📅 Daily AI Betting Digest\n\n"
    header += f"🎯 Found {len(bets)} value bets, showing top {len(top_bets)}:\n\n"
    
    # Create bet summaries
    bet_summaries = []
    for i, bet in enumerate(top_bets, 1):
        outcome_text = bet.get('outcome', 'UNKNOWN').upper()
        confidence = int(bet['model_prob'] * 100)
        risk_level = 'Low' if bet['model_prob'] > 0.8 else 'Medium' if bet['model_prob'] > 0.6 else 'High'
        
        summary = (
            f"{i}. {bet['sport'].upper()}: {bet['home_team']} vs {bet['away_team']}\n"
            f"   📊 {outcome_text} | 🧠 {confidence}% | 💰 {risk_level}\n"
            f"   📈 Odds: {bet['odds']}\n"
            f"   💭 {bet.get('reasoning', 'AI analysis')}"
        )
        bet_summaries.append(summary)
    
    # Combine into final message
    message = header + "\n\n".join(bet_summaries)
    
    # Add footer
    message += f"\n\n💡 Use /valuebets for more options or /predict for specific matches!"
    
    # Send the digest
    try:
        bot.send_message(chat_id=chat_id, text=message)
    except Exception as e:
        print(f"Error sending daily digest to {chat_id}: {e}")

# Background notification engine - Daily digest
# Sends notifications every 24 hours instead of every minute to reduce spam

def notification_loop(bot_token, interval=86400):  # 24 hours = 86400 seconds
    bot = Bot(token=bot_token)
    predictor = get_huggingface_predictor()
    
    while True:
        user_prefs = load_all_user_prefs()
        for chat_id, prefs in user_prefs.items():
            sport_pref = prefs.get('sport')
            team_pref = prefs.get('team')
            notify_pref = prefs.get('notify', 'high_confidence')
            
            # Collect all bets for this user
            user_bets = []
            
            for sport_key in SUPPORTED_SPORTS:
                if sport_pref and sport_key != sport_pref:
                    continue
                    
                odds = fetch_odds_for_sport(sport_key)
                if not odds:
                    continue
                
                # Process matches with Hugging Face predictor
                for match in odds[:10]:  # Increased limit since it's daily
                    match_data = {
                        'home_team': match.get('home_team', ''),
                        'away_team': match.get('away_team', ''),
                        'sport': sport_key,
                        'odds': match.get('odds', {})
                    }
                    
                    # Filter by team preference
                    if team_pref and (team_pref.lower() not in match_data['home_team'].lower() and team_pref.lower() not in match_data['away_team'].lower()):
                        continue
                    
                    prediction = predictor.predict_match(match_data)
                    if prediction and prediction['confidence'] > 0.7:
                        # Filter by notify preference
                        if notify_pref == 'high_confidence' and prediction['confidence'] <= 0.8:
                            continue
                        
                        bet = {
                            'sport': sport_key,
                            'home_team': match_data['home_team'],
                            'away_team': match_data['away_team'],
                            'odds': match_data['odds'],
                            'model_prob': prediction['confidence'],
                            'outcome': prediction['outcome'],
                            'reasoning': prediction['reasoning'][:100] + '...' if len(prediction['reasoning']) > 100 else prediction['reasoning']
                        }
                        
                        user_bets.append(bet)
            
            # Send daily digest if there are bets
            if user_bets:
                send_daily_digest(bot, chat_id, user_bets)
        
        time.sleep(interval)

# Function to start the notification engine (to be called from main.py)
def start_notification_engine(bot_token):
    t = threading.Thread(target=notification_loop, args=(bot_token,), daemon=True)
    t.start() 

# --- Command Handlers (paywall applied) ---

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = get_chat_id(update)
    if not chat_id:
        await safe_reply(update, "❌ Could not determine your chat ID. Please try again from a private chat.")
        return
    
    # Check if user is already validated
    if is_telegram_user_valid(str(chat_id)):
        await safe_reply(update, """🤖 Welcome back to the AI Betting Assistant Bot!

✅ Your Whop license is active. Available commands:
• /valuebets - Get AI-powered betting recommendations
• /predict <team1> <team2> <sport> - Get specific match predictions
• /set_sport <sport> - Set your preferred sport
• /set_team <team> - Set your preferred team
• /set_notify <level> - Set notification preferences
• /horse <name> - Get horse racing stats
• /status - Check your license status
• /unlink - Unlink your account

💡 Start with /valuebets to see current AI recommendations!""")
    else:
        await safe_reply(update, """🤖 Welcome to the AI Betting Assistant Bot!

🔒 This bot requires a one-time Whop purchase to access premium features.

💡 To get started:
1. Make a one-time purchase from your Whop store
2. Use /link <your_license_key> to connect your account
3. Start using all premium features!

📞 Need help? Contact support for assistance.

🆓 Available commands for unlinked users:
• /link <license_key> - Link your Whop account
• /help - Get help and support info""")

@paywall
async def valuebets(update: Update, context: ContextTypes.DEFAULT_TYPE):
    bets = []
    predictor = get_huggingface_predictor()
    
    for sport_key in SUPPORTED_SPORTS:
        odds = fetch_odds_for_sport(sport_key)
        if not odds:
            continue
        
        # Process each match with Hugging Face predictor
        for match in odds[:10]:  # Limit to first 10 matches per sport
            match_data = {
                'home_team': match.get('home_team', ''),
                'away_team': match.get('away_team', ''),
                'sport': sport_key,
                'odds': match.get('odds', {})
            }
            
            prediction = predictor.predict_match(match_data)
            if prediction and prediction['confidence'] > 0.7:
                bet = {
                    'sport': sport_key,
                    'home_team': match_data['home_team'],
                    'away_team': match_data['away_team'],
                    'odds': match_data['odds'],
                    'model_prob': prediction['confidence'],
                    'outcome': prediction['outcome'],
                    'reasoning': prediction['reasoning'][:100] + '...' if len(prediction['reasoning']) > 100 else prediction['reasoning']
                }
                bets.append(bet)
    
    high_conf_bets = [b for b in bets if b['model_prob'] > 0.8]
    if not high_conf_bets:
        await safe_reply(update, 'No high-confidence value bets found at the moment.')
        return
    
    msg = '\n\n'.join([
        f"{b['sport'].upper()}: {b['home_team']} vs {b['away_team']}\n"
        f"Prediction: {b['outcome'].upper()}\n"
        f"Confidence: {b['model_prob']:.2f}\n"
        f"Odds: {b['odds']}\n"
        f"Reasoning: {b['reasoning']}"
        for b in high_conf_bets[:5]
    ])
    await safe_reply(update, f"Top High-Confidence Value Bets:\n\n{msg}")

@paywall
async def predict(update: Update, context: ContextTypes.DEFAULT_TYPE):
    args = context.args if context.args else []
    if len(args) < 3:
        await safe_reply(update, 'Usage: /predict <home_team> <away_team> <sport>')
        return
    home_team, away_team, sport_key = args[0], args[1], args[2]
    if sport_key not in SUPPORTED_SPORTS:
        supported = ', '.join(SUPPORTED_SPORTS.keys())
        await safe_reply(update, f"Unknown sport. Supported: {supported}")
        return
    
    # Get Hugging Face predictor
    predictor = get_huggingface_predictor()
    
    # Create match data for prediction
    match_data = {
        'home_team': home_team,
        'away_team': away_team,
        'sport': sport_key,
        'odds': {
            'home': 2.0,
            'draw': 3.0,
            'away': 2.0
        }
    }
    
    # Try to get actual odds if available
    try:
        odds = fetch_odds_for_sport(sport_key)
        match = next((m for m in odds if m.get('home_team', '').lower() == home_team.lower() and m.get('away_team', '').lower() == away_team.lower()), None)
        if match and match.get('odds'):
            match_data['odds'] = match['odds']
    except Exception as e:
        print(f"Error fetching odds: {e}")
    
    # Get prediction from Hugging Face model
    prediction = predictor.predict_match(match_data)
    
    if prediction:
        outcome_text = prediction['outcome'].upper()
        confidence = prediction['confidence']
        reasoning = prediction['reasoning'][:200] + '...' if len(prediction['reasoning']) > 200 else prediction['reasoning']
        
        await safe_reply(update, 
            f"🤖 Hugging Face AI Prediction\n\n"
            f"Match: {home_team} vs {away_team} ({sport_key})\n"
            f"Predicted Outcome: {outcome_text}\n"
            f"Confidence: {confidence:.1%}\n"
            f"Odds: {match_data['odds']}\n\n"
            f"Reasoning: {reasoning}"
        )
    else:
        await safe_reply(update, f"Sorry, couldn't generate a prediction for {home_team} vs {away_team} at this time.")

@paywall
async def set_sport(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await safe_reply(update, "Usage: /set_sport <sport>")
        return
    sport = context.args[0]
    if sport not in SUPPORTED_SPORTS:
        await safe_reply(update, f"Unknown sport. Supported: {', '.join(SUPPORTED_SPORTS.keys())}")
        return
    chat_id = get_chat_id(update)
    if not chat_id:
        await safe_reply(update, "Could not determine your chat ID. Please try again from a private chat.")
        return
    save_user_pref(chat_id, 'sport', sport)
    await safe_reply(update, f"Preference saved: Only showing {sport} games.")

@paywall
async def set_team(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await safe_reply(update, "Usage: /set_team <team>")
        return
    team = ' '.join(context.args)
    chat_id = get_chat_id(update)
    if not chat_id:
        await safe_reply(update, "Could not determine your chat ID. Please try again from a private chat.")
        return
    save_user_pref(chat_id, 'team', team)
    await safe_reply(update, f"Preference saved: Only showing games for {team}.")

@paywall
async def set_notify(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await safe_reply(update, "Usage: /set_notify <high_confidence|all|favorites>")
        return
    notify = context.args[0]
    if notify not in ['high_confidence', 'all', 'favorites']:
        await safe_reply(update, "Unknown notify type. Use one of: high_confidence, all, favorites.")
        return
    chat_id = get_chat_id(update)
    if not chat_id:
        await safe_reply(update, "Could not determine your chat ID. Please try again from a private chat.")
        return
    save_user_pref(chat_id, 'notify', notify)
    await safe_reply(update, f"Notification preference saved: {notify}.") 

async def horse(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await safe_reply(update, "Usage: /horse <horse_name>")
        return
    horse_name = ' '.join(context.args)
    stats = scrape_betturtle_horse_stats(horse_name)
    if not stats:
        await safe_reply(update, "No stats found for this horse.")
        return
    msg = f"Stats for {horse_name}:\n" + '\n'.join([f"{k}: {v}" for k, v in stats.items()])
    await safe_reply(update, msg) 

async def link(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = get_chat_id(update)
    if not chat_id:
        await safe_reply(update, "❌ Could not determine your chat ID. Please try again from a private chat.")
        return
    
    # Check if already linked
    if is_telegram_user_valid(str(chat_id)):
        license_key = get_user_license(str(chat_id))
        masked_key = f"{license_key[:8]}...{license_key[-4:]}" if license_key else "Unknown"
        await safe_reply(update, f"""✅ Account Already Linked

🔗 Your account is connected to license: {masked_key}

💡 Available commands:
• /valuebets - Get AI recommendations
• /predict <team1> <team2> <sport> - Get predictions
• /status - Check license status
• /unlink - Disconnect your account""")
        return
    
    # Check if license key provided
    if not context.args:
        await safe_reply(update, """🔗 Link Your Whop Account

📝 Usage: /link <your_license_key>

💡 To find your license key:
1. Go to your Whop dashboard
2. Find your active subscription
3. Copy the license key
4. Use: /link <paste_key_here>

📞 Need help? Contact support for assistance.""")
        return
    
    license_key = context.args[0].strip()
    
    # Validate and link the license key
    if link_telegram_user(str(chat_id), license_key):
        await safe_reply(update, """✅ Account Successfully Linked!

🎉 Your Whop subscription is now connected!

🎯 You now have access to all premium features:
• /valuebets - AI-powered betting recommendations
• /predict <team1> <team2> <sport> - Match predictions
• /set_sport <sport> - Set preferred sport
• /set_team <team> - Set preferred team
• /set_notify <level> - Notification preferences
• /horse <name> - Horse racing stats

💡 Start with /valuebets to see AI recommendations!""")
    else:
        await safe_reply(update, """❌ Linking Failed

🔍 Possible reasons:
• Invalid license key
• License key already linked to another account
• Subscription expired or inactive
• License key not found

💡 Please:
1. License key is correct (copy/paste from Whop)
2. Subscription is active
3. Key hasn't been used on another Telegram account

📞 Still having issues? Contact support.""")

async def unlink(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = get_chat_id(update)
    if not chat_id:
        await safe_reply(update, "❌ Could not determine your chat ID. Please try again from a private chat.")
        return
    
    if unlink_telegram_user(str(chat_id)):
        await safe_reply(update, """✅ Account Successfully Unlinked

🔓 Your Telegram account has been disconnected from Whop.

💡 To regain access:
1. Use /link <license_key> to reconnect
2. Or contact support if you need help

📞 Questions? Reach out to support.""")
    else:
        await safe_reply(update, """ℹ️ Account Not Linked

🔍 Your account wasn't linked to any Whop purchase.

💡 To get access:
1. Make a one-time purchase from your Whop store
2. Use /link <license_key> to connect

📞 Need help? Contact support.""")

async def status(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = get_chat_id(update)
    if not chat_id:
        await safe_reply(update, "❌ Could not determine your chat ID. Please try again from a private chat.")
        return
    
    license_key = get_user_license(str(chat_id))
    if not license_key:
        await safe_reply(update, """❌ Account Not Linked

🔍 Status: No valid license found

💡 To get access:
1. Make a one-time purchase from your Whop store
2. Use /link <license_key> to connect your account

📞 Need help? Contact support."""
        return
    
    # Get detailed user info from Whop
    from whop_client import WhopClient
    try:
        client = WhopClient()
        user_info = client.get_user_info(license_key)
        
        if user_info and user_info.get('valid'):
            status_emoji = "✅" if user_info.get('status') == 'active' else "⚠️"
            masked_key = f"{license_key[:8]}...{license_key[-4:]}"
            
            status_text = f"""{status_emoji} License Status

🔗 License: {masked_key}
📊 Status: {user_info.get('status', 'Unknown').title()}
✅ Valid: {'Yes' if user_info.get('valid') else 'No'}
📧 Email: {user_info.get('email', 'Not provided')}

💡 All premium features are available!"""
            
            if user_info.get('expires_at'):
                import datetime
                expires = datetime.datetime.fromtimestamp(user_info['expires_at'])
                status_text += f"\n⏰ Expires: {expires.strftime('%Y-%m-%d %H:%M')}"
                
        else:
            status_text = """❌ License Invalid

🔍 Your linked license is not valid.

💡 Please:
1. Check your Whop purchase status
2. Contact support if issues persist

📞 Need help? Reach out to support."""
            
        await safe_reply(update, status_text)
        
    except Exception as e:
        await safe_reply(update, """⚠️ Status Check Failed

🔍 Unable to verify license status.

💡 This might be temporary. Try again later or contact support.

📞 Need help? Reach out to support.""")

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = get_chat_id(update)
    if not chat_id:
        await safe_reply(update, "❌ Could not determine your chat ID. Please try again from a private chat.")
        return
    
    if is_telegram_user_valid(str(chat_id)):
        await safe_reply(update, """🆘 Help & Support - Premium User

✅ You have access to all features:

🎯 **Betting Commands:**
• /valuebets - AI betting recommendations
• /predict <team1> <team2> <sport> - Match predictions
• /horse <name> - Horse racing statistics

⚙️ **Settings:**
• /set_sport <sport> - Set preferred sport
• /set_team <team> - Set preferred team  
• /set_notify <level> - Notification settings

👤 **Account:**
• /status - Check license status
• /unlink - Disconnect account

📞 **Support:**
Need help? Contact our support team for assistance.""")
    else:
        await safe_reply(update, """🆘 Help & Support

🔒 **Getting Access:**
1. Make a one-time purchase from your Whop store
2. Use /link <license_key> to connect
3. Access all premium features!

💡 **Available Commands:**
• /link <license_key> - Connect your account
• /help - This help message

📞 **Support:**
Need help? Contact our support team:
• Finding your license key
• Purchase issues
• Technical problems

🛒 **Purchase:**
Visit your Whop store to get lifetime access!""")

if __name__ == '__main__':
    # Assuming BOT_TOKEN is defined elsewhere or passed as an argument
    # For demonstration, let's set a placeholder
    BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')
    if not BOT_TOKEN:
        print("TELEGRAM_BOT_TOKEN not set in environment variables.")
        sys.exit(1)

    start_notification_engine(BOT_TOKEN)
    from telegram.ext import ApplicationBuilder, CommandHandler
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler('start', start))
    app.add_handler(CommandHandler('valuebets', valuebets))
    app.add_handler(CommandHandler('predict', predict))
    app.add_handler(CommandHandler('set_sport', set_sport))
    app.add_handler(CommandHandler('set_team', set_team))
    app.add_handler(CommandHandler('set_notify', set_notify))
    app.add_handler(CommandHandler('horse', horse))
    app.add_handler(CommandHandler('link', link))
    app.add_handler(CommandHandler('unlink', unlink))
    app.add_handler(CommandHandler('status', status))
    app.add_handler(CommandHandler('help', help_command))
    app.run_polling() 