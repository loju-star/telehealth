# 🤖 AI Betting Assistant Bot with Whop Integration

This AI Betting Assistant Bot requires a valid **Whop subscription** for access to premium features.

## 🔒 Whop Subscription Required

### 🎯 **Premium Features**
- **Whop Integration**: Secure subscription validation
- **License Key Linking**: Connect your Whop account
- **Premium Access**: All features behind paywall
- **Subscription Management**: Status checking and account control

### 🚀 **Available Commands**

#### For Unlinked Users:
- `/start` - Welcome message and linking instructions
- `/link <license_key>` - Link your Whop subscription
- `/help` - Get help and support information
- `/pay` - Information about purchasing access

#### For Premium Users:
- `/valuebets` - Get AI-powered betting recommendations
- `/predict <team1> <team2> <sport>` - Get specific match predictions
- `/set_sport <sport>` - Set preferred sport for notifications
- `/set_team <team>` - Set preferred team for notifications
- `/set_notify <level>` - Set notification preferences
- `/horse <name>` - Get horse racing statistics
- `/status` - Check subscription status
- `/unlink` - Disconnect your account

## 🛠️ Setup & Installation

### Prerequisites
- Python 3.8+
- Telegram Bot Token
- **Whop API Key** (required for user validation)
- **Whop Product ID** (required for subscription checking)
- Hugging Face API Token (optional, for API fallback)

### Installation

1. **Clone or download the bot files**
2. **Install dependencies**:
```bash
cd bot_free
pip install -r requirements.txt
```

3. **Set environment variables**:
```bash
# Required
TELEGRAM_BOT_TOKEN=your_telegram_bot_token
WHOP_API_KEY=your_whop_api_key
WHOP_PRODUCT_ID=your_whop_product_id

# Optional (for Hugging Face API fallback)
HUGGINGFACE_API_TOKEN=your_huggingface_token
HUGGINGFACE_MODEL=microsoft/DialoGPT-medium
USE_LOCAL_MODELS=true
```

4. **Run the bot**:
```bash
python main.py
```

### Windows Quick Start
```bash
start_bot.bat
```

## 🎯 Features

### AI-Powered Predictions
- **Hugging Face Models**: Local AI inference with GPU acceleration
- **Multiple Sports**: 17+ sports supported
- **Confidence Scoring**: AI provides confidence levels for predictions
- **Detailed Reasoning**: AI explains prediction logic

### Daily Notifications
- **24-Hour Schedule**: Daily digest of value bets
- **Personalized**: Based on user preferences
- **Smart Filtering**: Only high-confidence predictions

### User Preferences
- **Sport Filtering**: Focus on specific sports
- **Team Tracking**: Follow specific teams
- **Notification Control**: Set confidence thresholds

## 📊 Supported Sports

| Sport | Key | Markets |
|-------|-----|---------|
| Football/Soccer | `soccer` | h2h, totals, spreads |
| NBA Basketball | `basketball_nba` | h2h, totals, spreads |
| NFL Football | `americanfootball_nfl` | h2h, totals, spreads |
| MLB Baseball | `baseball_mlb` | h2h, totals, runline |
| Tennis | `tennis` | h2h, totals |
| NHL Hockey | `icehockey_nhl` | h2h, totals |
| And 10+ more... | | |

## 🔧 Configuration

### Environment Variables
```bash
# Required
TELEGRAM_BOT_TOKEN=your_bot_token
WHOP_API_KEY=your_whop_api_key
WHOP_PRODUCT_ID=your_whop_product_id

# Optional - Hugging Face Configuration
HUGGINGFACE_MODEL=microsoft/DialoGPT-medium
HUGGINGFACE_API_TOKEN=your_api_token
USE_LOCAL_MODELS=true

# Optional - Redis (for caching)
REDIS_URL=redis://localhost:6379/0
```

### Model Options
- **microsoft/DialoGPT-medium** (default) - Good balance
- **microsoft/DialoGPT-large** - Higher quality, slower
- **gpt2** - Fast, smaller model
- **EleutherAI/gpt-neo-125M** - Good performance

## 🧪 Testing

Run the test scripts to verify integrations:

**Test Hugging Face integration:**
```bash
python test_huggingface.py
```

**Test Whop integration:**
```bash
python test_whop_integration.py
```

## 📱 Usage Examples

### Link Your Account (Required First)
```
/link your_whop_license_key_here
```

### Check Subscription Status
```
/status
```

### Get Current Value Bets (Premium)
```
/valuebets
```

### Get Specific Match Prediction (Premium)
```
/predict Arsenal Chelsea soccer
```

### Set Sport Preference (Premium)
```
/set_sport basketball_nba
```

### Set Team Preference (Premium)
```
/set_team Lakers
```

### Set Notification Level (Premium)
```
/set_notify high_confidence
```

## 🎯 Whop Integration Benefits

### For Users
- **Secure Access**: Validated subscriptions only
- **Easy Linking**: Simple license key connection
- **Status Tracking**: Real-time subscription monitoring
- **Account Control**: Link/unlink functionality

### For Developers
- **Revenue Protection**: Secure paywall implementation
- **User Management**: Automated subscription validation
- **Scalable**: Handles multiple users efficiently
- **API Integration**: Direct Whop API connectivity

## 🔄 Migration from Free Version

If you're migrating from the free version:

1. **Environment Setup**: Add Whop API credentials
2. **User Linking**: Users must link their accounts
3. **Premium Access**: Features now behind paywall
4. **Same AI Quality**: Identical prediction capabilities

## 🛡️ Privacy & Security

- **Local Processing**: AI models run locally when possible
- **No Data Collection**: User data stays private
- **No Tracking**: No analytics or tracking
- **Open Source**: Transparent codebase

## 🚀 Performance

### Local Models
- **GPU Acceleration**: Uses CUDA when available
- **Fast Inference**: Optimized for real-time predictions
- **Memory Efficient**: Smart model loading

### API Fallback
- **Reliability**: Falls back to API if local models fail
- **Consistent Performance**: API provides stable results
- **Optional**: Only used if configured

## 📈 Future Enhancements

Potential improvements for the Whop-integrated version:
1. **Subscription Tiers**: Different access levels
2. **Advanced Analytics**: Historical performance tracking
3. **Custom Training**: Fine-tuned models for betting
4. **Mobile App**: Native mobile application
5. **Web Interface**: Web-based dashboard
6. **Auto-renewal**: Seamless subscription management

## 🤝 Contributing

This is an open-source project. Contributions are welcome:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## 📄 License

This project is open source and available under the MIT License.

## 🆘 Support

For support or questions:
- Check the user manual: `USER_MANUAL.md`
- Review the technical documentation: `README_HUGGINGFACE.md`
- Test the integration: `test_huggingface.py`

---

**🎉 Enjoy your FREE AI Betting Assistant Bot!** 