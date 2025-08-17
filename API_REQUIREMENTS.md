# 🔌 API Requirements for FREE AI Betting Assistant Bot

## 📋 Overview

The FREE AI Betting Assistant Bot requires several APIs and external services. This document outlines what's needed, what's optional, and how to set them up.

## 🎯 Required APIs

### 1. **Telegram Bot API** ⭐ REQUIRED

**Purpose**: Core bot functionality
**Status**: **MANDATORY** - Bot cannot function without this

#### Setup Instructions:
1. **Message @BotFather** on Telegram
2. **Send `/newbot`**
3. **Choose a name** for your bot
4. **Choose a username** (must end in 'bot')
5. **Copy the token** provided

#### Environment Variable:
```bash
TELEGRAM_BOT_TOKEN=your_token_here
```

#### Cost: **FREE**
- No usage limits
- No cost for basic bot functionality

---

## 🔧 Optional APIs (Enhanced Functionality)

### 2. **Hugging Face API** ⭐ OPTIONAL

**Purpose**: AI model API fallback
**Status**: **OPTIONAL** - Bot works with enhanced heuristics

#### When Needed:
- If you want AI-powered predictions (local models)
- For faster inference (API vs local)
- As backup when local models unavailable
- **Note**: Bot works perfectly without this using advanced odds analysis

#### Setup Instructions:
1. **Go to** https://huggingface.co/settings/tokens
2. **Create new token**
3. **Copy token**

#### Environment Variables:
```bash
HUGGINGFACE_API_TOKEN=your_token_here
HUGGINGFACE_MODEL=microsoft/DialoGPT-medium
USE_LOCAL_MODELS=true
```

#### Cost: **FREE** (with limits)
- Free tier available
- Rate limits apply
- Pay-per-use for higher usage

### 3. **The Odds API** ⭐ OPTIONAL

**Purpose**: Live betting odds data
**Status**: **OPTIONAL** - Bot uses fallback data

#### When Needed:
- For real-time betting odds
- Enhanced prediction accuracy
- Live market data

#### Setup Instructions:
1. **Go to** https://the-odds-api.com/
2. **Sign up** for free account
3. **Get API key** from dashboard

#### Environment Variables:
```bash
ODDS_API_KEY=your_api_key_here
ODDS_API_BASE_URL=https://api.the-odds-api.com/v4
```

#### Cost: **FREE** (with limits)
- Free tier: 500 requests/month
- Paid plans available
- Real-time odds data

### 4. **Redis** ⭐ OPTIONAL

**Purpose**: Caching and session management
**Status**: **OPTIONAL** - Bot uses memory cache

#### When Needed:
- For production deployments
- Better performance with high usage
- Persistent caching

#### Setup Instructions:
1. **Install Redis** on server
2. **Configure connection**

#### Environment Variable:
```bash
REDIS_URL=redis://localhost:6379/0
```

#### Cost: **FREE** (self-hosted)
- Open source
- No licensing costs
- Server resources only

---

## 🚀 Fallback Implementations

### What Happens Without APIs?

The bot includes **comprehensive fallback systems**:

#### 1. **Hugging Face Fallback**
- **Local Models**: Downloads and runs AI models locally (if successful)
- **Enhanced Heuristics**: Advanced odds analysis with detailed reasoning
- **No API Required**: Works completely offline with sophisticated analysis

#### 2. **Odds API Fallback**
- **Mock Data**: Realistic betting odds data
- **Sample Matches**: Popular teams and sports
- **Always Available**: No external dependencies

#### 3. **Redis Fallback**
- **Memory Cache**: In-memory caching
- **File Storage**: Local file-based storage
- **No Database Required**: Works without Redis

---

## 📊 API Usage Summary

| API | Required | Purpose | Cost | Fallback |
|-----|----------|---------|------|----------|
| **Telegram Bot** | ✅ Yes | Core functionality | Free | None |
| **Hugging Face** | ❌ No | AI API fallback | Free* | Local models |
| **Odds API** | ❌ No | Live odds data | Free* | Mock data |
| **Redis** | ❌ No | Caching | Free | Memory cache |

*Free with usage limits

---

## 🔧 Setup Priority

### **Minimum Setup** (Bot Works)
```bash
# Only this is required
TELEGRAM_BOT_TOKEN=your_token_here
```

### **Enhanced Setup** (Better Performance)
```bash
# Required
TELEGRAM_BOT_TOKEN=your_token_here

# Optional - for better AI
HUGGINGFACE_API_TOKEN=your_token_here
USE_LOCAL_MODELS=true

# Optional - for live odds
ODDS_API_KEY=your_api_key_here

# Optional - for caching
REDIS_URL=redis://localhost:6379/0
```

### **Production Setup** (Full Features)
```bash
# All APIs configured
TELEGRAM_BOT_TOKEN=your_token_here
HUGGINGFACE_API_TOKEN=your_token_here
HUGGINGFACE_MODEL=microsoft/DialoGPT-medium
USE_LOCAL_MODELS=true
ODDS_API_KEY=your_api_key_here
ODDS_API_BASE_URL=https://api.the-odds-api.com/v4
REDIS_URL=redis://localhost:6379/0
DEBUG=false
```

---

## 🎯 Getting Started

### **Step 1: Essential Setup**
1. **Get Telegram Bot Token** (required)
2. **Set environment variable**
3. **Test bot** - it will work with fallbacks

### **Step 2: Enhanced Setup** (Optional)
1. **Add Hugging Face token** for better AI
2. **Add Odds API key** for live data
3. **Configure Redis** for caching

### **Step 3: Production Setup** (Optional)
1. **Monitor API usage**
2. **Set up alerts** for rate limits
3. **Optimize configuration**

---

## 💰 Cost Breakdown

### **Free Tier Usage**
- **Telegram Bot**: Unlimited (free)
- **Hugging Face**: Limited requests (free)
- **Odds API**: 500 requests/month (free)
- **Redis**: Self-hosted (free)

### **Estimated Monthly Costs**
- **Minimum Setup**: $0/month
- **Enhanced Setup**: $0-10/month
- **Production Setup**: $0-50/month

---

## 🔍 API Monitoring

### **Rate Limits**
- **Telegram**: No limits
- **Hugging Face**: Varies by plan
- **Odds API**: 500/month (free)
- **Redis**: No limits

### **Error Handling**
The bot includes comprehensive error handling:
- **API failures** → Fallback data
- **Rate limits** → Cached responses
- **Network issues** → Local processing
- **Service outages** → Mock data

---

## 🛠️ Troubleshooting

### **Common Issues**

#### 1. **Telegram Bot Not Responding**
```bash
# Check token
echo $TELEGRAM_BOT_TOKEN

# Test bot
curl "https://api.telegram.org/bot$TELEGRAM_BOT_TOKEN/getMe"
```

#### 2. **AI Models Not Loading**
```bash
# Check Hugging Face token
echo $HUGGINGFACE_API_TOKEN

# Enable debug mode
DEBUG=true
```

#### 3. **No Odds Data**
```bash
# Check Odds API key
echo $ODDS_API_KEY

# Test API
curl "https://api.the-odds-api.com/v4/sports?apiKey=$ODDS_API_KEY"
```

### **Debug Mode**
```bash
# Enable detailed logging
DEBUG=true

# Check logs
tail -f bot.log
```

---

## 📈 Scaling Considerations

### **Low Usage** (< 100 users)
- **Free APIs** sufficient
- **Local models** work fine
- **Memory cache** adequate

### **Medium Usage** (100-1000 users)
- **Monitor rate limits**
- **Consider paid plans**
- **Add Redis caching**

### **High Usage** (> 1000 users)
- **Upgrade API plans**
- **Optimize caching**
- **Consider dedicated servers**

---

## 🎉 Summary

### **What You Need:**
1. **Telegram Bot Token** (required)
2. **Everything else is optional**

### **What You Get:**
- **Fully functional bot** with sophisticated fallbacks
- **AI predictions** (local models) or **Enhanced odds analysis** (no AI needed)
- **Betting recommendations** (mock or live)
- **Daily notifications** (24-hour schedule)
- **All features** working immediately with **zero API dependencies**

### **Next Steps:**
1. **Get Telegram token**
2. **Deploy bot**
3. **Test functionality**
4. **Add optional APIs** as needed

---

**🎉 Your FREE AI Betting Assistant Bot is ready to deploy with minimal API requirements!** 