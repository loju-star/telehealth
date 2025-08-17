# 🚀 Railway Deployment Guide for FREE AI Betting Assistant Bot

## 📋 Prerequisites

### Railway Account Setup
- Railway account (free tier available)
- GitHub account for repository connection
- Credit card for verification (Railway free tier: $5/month credit)

### Required Information
- **Telegram Bot Token**: Get from @BotFather
- **Whop API credentials**: From your Whop Business Dashboard

## 🎯 Railway Deployment (Recommended)

Railway is a modern, simple deployment platform that's perfect for Telegram bots. It offers:
- **Easy deployment** from GitHub
- **Automatic scaling**
- **Built-in monitoring**
- **Simple environment variable management**
- **$5/month free credit** (enough for small bots)

---

## 🚀 Quick Railway Deployment

### Step 1: Prepare Your Repository
```bash
# Make sure all Railway files are in your repository
git add .
git commit -m "Add Railway deployment configuration"
git push origin main
```

### Step 2: Deploy to Railway
1. Go to [railway.app](https://railway.app)
2. Sign up/login with GitHub
3. Click **"New Project"**
4. Select **"Deploy from GitHub repo"**
5. Choose your bot repository
6. Railway will automatically detect the Dockerfile

### Step 3: Set Environment Variables
In Railway dashboard, go to your project → **Variables** tab and add:

```env
TELEGRAM_BOT_TOKEN=your_telegram_bot_token_here
WHOP_API_KEY=d9drLMGx_dSjTltYLzSGgRzavmu1tDokRg2V33wEd-4
WHOP_APP_ID=app_WRG6juS3HpRNlX
WHOP_AGENT_USER_ID=user_SQe9QpotDBM2q
WHOP_COMPANY_ID=biz_xqBaUGetqnE8d2
USE_LOCAL_MODELS=true
DEBUG=false
```

### Step 4: Deploy
- Railway will automatically build and deploy your bot
- Check the **Deployments** tab for build status
- View logs in the **Logs** tab

---

## 🔧 Railway Configuration Files

The following files have been created for Railway deployment:

### `railway.json`
```json
{
  "$schema": "https://railway.app/railway.schema.json",
  "build": {
    "builder": "DOCKERFILE",
    "dockerfilePath": "Dockerfile"
  },
  "deploy": {
    "startCommand": "python main.py",
    "healthcheckPath": "/health",
    "healthcheckTimeout": 300,
    "restartPolicyType": "ON_FAILURE",
    "restartPolicyMaxRetries": 10
  }
}
```

### `Procfile`
```
web: python main.py
```

### Updated `Dockerfile`
- Uses `requirements.txt` instead of `requirements_ibm.txt`
- Optimized for Railway's container environment
- Includes health check endpoint on port 8080

---

## 💰 Cost Comparison: Railway vs IBM Cloud

### Railway
- **Free tier**: $5/month credit (no cost for small usage)
- **Paid**: $0.000463 per GB-hour
- **Estimated**: $0-10/month for typical bot usage
- **Benefits**: Simple setup, automatic scaling, built-in monitoring

### IBM Cloud (Previous)
- **Code Engine**: $10-25/month
- **Kubernetes**: $65-115/month
- **Virtual Server**: $50-65/month
- **Complexity**: High setup complexity, manual configuration

**Railway is significantly cheaper and easier to manage!**

---

## 🔍 Monitoring and Logs

### Railway Dashboard
- **Metrics**: CPU, Memory, Network usage
- **Logs**: Real-time application logs
- **Deployments**: Build history and status
- **Analytics**: Request patterns and performance

### Accessing Logs
```bash
# Install Railway CLI (optional)
npm install -g @railway/cli

# Login and view logs
railway login
railway logs
```

---

## 🔒 Security Best Practices

### Environment Variables
- Set all sensitive data in Railway dashboard
- Never commit `.env` files to repository
- Use Railway's built-in secrets management

### Network Security
- Railway provides HTTPS by default
- Automatic DDoS protection
- Secure container isolation

---

## 🚨 Troubleshooting

### Common Issues

**Build Failures:**
```bash
# Check build logs in Railway dashboard
# Ensure Dockerfile uses correct requirements.txt
# Verify all dependencies are in requirements.txt
```

**Bot Not Responding:**
```bash
# Check application logs in Railway dashboard
# Verify TELEGRAM_BOT_TOKEN is set correctly
# Ensure bot is not running elsewhere (Telegram allows only one instance)
```

**Memory Issues:**
```bash
# Railway free tier: 512MB RAM
# Optimize model loading in your code
# Consider upgrading to paid plan if needed
```

---

## 🎉 Migration Steps from IBM Cloud

### 1. **Stop IBM Cloud Deployment**
```bash
# Stop IBM Code Engine application
ibmcloud ce application delete --name free-betting-bot

# Or stop Kubernetes deployment
kubectl delete deployment free-betting-bot
```

### 2. **Update Repository**
- All Railway files are already created
- Remove IBM-specific files if desired:
  - `deploy_ibm.md`
  - `ibm_deployment.yaml`
  - `ibm_utils.py`
  - `start_ibm_bot.bat`

### 3. **Deploy to Railway**
- Follow the Quick Railway Deployment steps above
- Set environment variables in Railway dashboard
- Monitor deployment in Railway logs

### 4. **Test Deployment**
- Send `/start` command to your Telegram bot
- Verify all commands work correctly
- Check Railway logs for any errors

---

## 🌟 Railway Advantages

✅ **Simpler Setup**: No CLI tools, no complex configurations
✅ **Cheaper**: $0-10/month vs $50-115/month on IBM
✅ **Faster Deployment**: Deploy in minutes, not hours
✅ **Better Monitoring**: Built-in metrics and logging
✅ **Automatic Scaling**: Handles traffic spikes automatically
✅ **GitHub Integration**: Auto-deploy on code changes
✅ **Modern Platform**: Built for developers, not enterprises

---

## 📞 Support

- **Railway Docs**: [docs.railway.app](https://docs.railway.app)
- **Railway Discord**: Active community support
- **GitHub Issues**: For bot-specific problems

**Your bot is now ready for Railway deployment!** 🎉
