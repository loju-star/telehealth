# 🤖 FREE AI Betting Assistant Bot - Complete User Manual

## 📋 Table of Contents
1. [Getting Started](#getting-started)
2. [Bot Commands](#bot-commands)
3. [AI Predictions](#ai-predictions)
4. [Notifications](#notifications)
5. [User Preferences](#user-preferences)
6. [Payment & Access](#payment--access)
7. [Supported Sports](#supported-sports)
8. [Troubleshooting](#troubleshooting)
9. [Tips & Best Practices](#tips--best-practices)

---

## 🚀 Getting Started

### First Time Setup
1. **Start the bot**: Send `/start` to begin
2. **All features unlocked**: No payment or account linking required
3. **Start using immediately**: All commands work right away

### Quick Start Commands
- `/valuebets` - Get current AI-powered betting recommendations
- `/predict <team1> <team2> <sport>` - Get AI prediction for specific match
- `/set_sport <sport>` - Set your preferred sport for notifications

---

## 📱 Bot Commands

### 🎯 Core Commands

#### `/start`
**Purpose**: Initialize the bot and get welcome message
**Usage**: `/start`
**Response**: Welcome message with all available features

#### `/valuebets`
**Purpose**: Get current high-confidence value bets from AI
**Usage**: `/valuebets`
**Response**: Top 5 high-confidence betting opportunities with AI analysis

**Example Response**:
```
Top High-Confidence Value Bets:

FOOTBALL: Manchester United vs Liverpool
Prediction: HOME
Confidence: 0.85
Odds: {'home': 2.1, 'draw': 3.2, 'away': 3.5}
Reasoning: Strong home form and recent performance...
```

#### `/predict`
**Purpose**: Get AI prediction for specific match
**Usage**: `/predict <home_team> <away_team> <sport>`
**Example**: `/predict Arsenal Chelsea soccer`

**Response Format**:
```
🤖 Hugging Face AI Prediction

Match: Arsenal vs Chelsea (soccer)
Predicted Outcome: DRAW
Confidence: 75.0%
Odds: {'home': 2.1, 'draw': 3.0, 'away': 3.5}

Reasoning: Based on recent form and head-to-head statistics...
```

### ⚙️ Preference Commands

#### `/set_sport`
**Purpose**: Set preferred sport for notifications
**Usage**: `/set_sport <sport>`
**Examples**: 
- `/set_sport soccer`
- `/set_sport basketball_nba`
- `/set_sport americanfootball_nfl`

**Available Sports**: See [Supported Sports](#supported-sports) section

#### `/set_team`
**Purpose**: Set preferred team for notifications
**Usage**: `/set_team <team_name>`
**Examples**:
- `/set_team Manchester United`
- `/set_team Lakers`
- `/set_team Patriots`

#### `/set_notify`
**Purpose**: Set notification confidence level
**Usage**: `/set_notify <level>`
**Options**:
- `high_confidence` - Only 80%+ confidence predictions
- `all` - All predictions above 70% confidence
- `favorites` - Only favorite teams (when implemented)

### 💳 Payment Commands

#### `/pay`
**Purpose**: Shows that the bot is completely free
**Usage**: `/pay`
**Response**: Confirmation that all features are free and unlocked

### 🔗 Account Commands

#### `/link`
**Purpose**: Shows that account linking is not required
**Usage**: `/link`
**Note**: No account linking needed in free version

#### `/link_code`
**Purpose**: Shows that account linking is not required
**Usage**: `/link_code`
**Note**: No account linking needed in free version

### 🐎 Special Commands

#### `/horse`
**Purpose**: Get horse racing statistics
**Usage**: `/horse <horse_name>`
**Example**: `/horse Secretariat`

---

## 🤖 AI Predictions

### How AI Works
The bot uses **Hugging Face AI models** to analyze:
- Team performance data
- Head-to-head statistics
- Current betting odds
- Recent form and trends

### Prediction Components
1. **Outcome**: HOME, AWAY, or DRAW
2. **Confidence**: Percentage (0-100%)
3. **Risk Level**: Low, Medium, or High
4. **Reasoning**: AI explanation of prediction
5. **Odds**: Current betting odds

### Confidence Levels
- **80%+**: High confidence (Low risk)
- **70-79%**: Medium confidence (Medium risk)
- **Below 70%**: Not shown in recommendations

---

## 🔔 Notifications

### Daily Digest
- **Schedule**: Every 24 hours
- **Content**: Top 5 value bets with AI analysis
- **Personalization**: Based on your preferences

### Daily Digest Format
```
📅 Daily AI Betting Digest

🎯 Found 12 value bets, showing top 5:

1. FOOTBALL: Manchester United vs Liverpool
   📊 HOME | 🧠 85% | 💰 Low
   📈 Odds: {'home': 2.1, 'draw': 3.2, 'away': 3.5}
   💭 AI analysis based on recent form...

💡 Use /valuebets for more options or /predict for specific matches!
```

### Notification Preferences
- **Sport Filter**: Only receive notifications for specific sports
- **Team Filter**: Only receive notifications for specific teams
- **Confidence Filter**: Control minimum confidence level

---

## ⚙️ User Preferences

### Managing Preferences
All preferences are stored locally and persist between sessions.

### Preference Commands Summary
| Command | Purpose | Example |
|---------|---------|---------|
| `/set_sport` | Set preferred sport | `/set_sport soccer` |
| `/set_team` | Set preferred team | `/set_team Lakers` |
| `/set_notify` | Set confidence level | `/set_notify high_confidence` |

### Default Settings
- **Sport**: All sports
- **Team**: All teams
- **Notifications**: High confidence only (80%+)

---

## 💳 Payment & Access

### Access Levels
- **FREE**: Full access to all features (no payment required)
- **No Restrictions**: All commands and features available
- **No Account Required**: Start using immediately

### No Payment Required
- All features are completely free
- No payment links or subscriptions
- No account linking required
- Full AI capabilities available

### Getting Started
1. Send `/start` to begin
2. All features are immediately available
3. Start using AI predictions right away

---

## 🏈 Supported Sports

### Available Sports
| Sport Key | Full Name | Markets |
|-----------|-----------|---------|
| `soccer` | Football/Soccer | h2h, totals, spreads |
| `basketball_nba` | NBA Basketball | h2h, totals, spreads |
| `basketball_ncaab` | College Basketball | h2h, totals, spreads |
| `americanfootball_nfl` | NFL Football | h2h, totals, spreads |
| `americanfootball_ncaaf` | College Football | h2h, totals, spreads |
| `baseball_mlb` | MLB Baseball | h2h, totals, runline |
| `tennis` | Tennis | h2h, totals |
| `icehockey_nhl` | NHL Hockey | h2h, totals |
| `rugby_union` | Rugby Union | h2h, totals |
| `cricket_test_match` | Cricket Test | h2h, totals |
| `mma_mixed_martial_arts` | MMA | h2h |
| `boxing` | Boxing | h2h |
| `golf_pga_championship` | PGA Golf | h2h, winner |
| `f1` | Formula 1 | h2h, winner |
| `darts` | Darts | h2h, totals |
| `horseracing` | Horse Racing | win, place, show |

### Market Types
- **h2h**: Head-to-head (win/lose)
- **totals**: Over/under scores
- **spreads**: Point spreads
- **runline**: Baseball run line
- **winner**: Tournament winner

---

## 🔧 Troubleshooting

### Common Issues

#### "This is a premium bot" Message
**Problem**: This shouldn't appear in the free version
**Solution**: If you see this, restart the bot or check configuration

#### "No high-confidence value bets found"
**Problem**: No bets meet confidence threshold
**Solution**: 
- Try `/predict` for specific matches
- Check back later for new opportunities
- Lower confidence threshold with `/set_notify all`

#### "Unknown sport" Error
**Problem**: Invalid sport name
**Solution**: Use exact sport key from [Supported Sports](#supported-sports)

#### "Could not determine your chat ID"
**Problem**: Bot can't identify your chat
**Solution**: Send command from private chat with bot

#### "Failed to link" Error
**Problem**: This shouldn't appear in the free version
**Solution**: Account linking is not required in the free version

### Error Messages
| Error | Meaning | Solution |
|-------|---------|----------|
| "Usage: /command <parameters>" | Wrong command format | Check command syntax |
| "Unknown sport" | Invalid sport name | Use correct sport key |
| "Match not found" | Teams not in current odds | Check team names |
| "No stats found" | Horse data unavailable | Try different horse name |

---

## 💡 Tips & Best Practices

### Getting the Best Results

#### 1. Set Your Preferences
- Use `/set_sport` to focus on your favorite sports
- Use `/set_team` to track specific teams
- Use `/set_notify` to control notification frequency

#### 2. Use Manual Commands
- `/valuebets` for current opportunities
- `/predict` for specific match analysis
- Check back regularly for new predictions

#### 3. Understand Confidence Levels
- **High (80%+)**: Strong recommendations
- **Medium (70-79%)**: Good opportunities
- **Below 70%**: Not recommended

#### 4. Combine with Research
- Use AI predictions as one tool
- Research teams and conditions
- Consider multiple factors

### Best Practices

#### Daily Routine
1. Check daily digest (automatic)
2. Use `/valuebets` for current opportunities
3. Research specific matches with `/predict`
4. Update preferences as needed

#### Risk Management
- Start with high-confidence bets
- Don't bet more than you can afford
- Use AI as guidance, not guarantee
- Diversify across sports and bet types

#### Account Management
- Link your account for PRO benefits
- Keep preferences updated
- Monitor notification settings

### Advanced Usage

#### Multiple Sports Strategy
```
1. Set primary sport: /set_sport soccer
2. Check value bets: /valuebets
3. Research specific match: /predict Arsenal Chelsea soccer
4. Switch to basketball: /set_sport basketball_nba
5. Repeat process
```

#### Team Tracking
```
1. Set favorite team: /set_team Manchester United
2. Get daily notifications for team matches
3. Use /predict for specific team analysis
4. Monitor team performance trends
```

---

## 📞 Support

### Getting Help
- Check this manual for common issues
- Verify command syntax
- Ensure you have proper access level
- Contact support for technical issues

### Command Reference
| Command | Access | Purpose |
|---------|--------|---------|
| `/start` | Free | Initialize bot |
| `/valuebets` | Free | Get AI recommendations |
| `/predict` | Free | Specific match prediction |
| `/set_sport` | Free | Set sport preference |
| `/set_team` | Free | Set team preference |
| `/set_notify` | Free | Set notification level |
| `/pay` | Free | Shows everything is free |
| `/link` | Free | Shows no linking needed |
| `/horse` | Free | Horse racing stats |

---

## 🔄 Updates & Changes

### Recent Updates
- **24-hour notifications**: Reduced from every minute to daily digest
- **Hugging Face AI**: Replaced OpenAI with local AI models
- **Enhanced predictions**: Better reasoning and confidence scoring
- **Improved UI**: Better formatted messages and emojis

### Future Features
- More sports and markets
- Advanced analytics
- Historical performance tracking
- Custom betting strategies

---

*This manual covers all current features of the AI Betting Assistant Bot. For technical support or feature requests, please contact the development team.* 