# Railway Health Check Configuration Guide

## Overview
Your AI Betting Bot is now configured to pass Railway's health checks. This guide explains what was implemented and how to verify it works.

## What Was Configured

### 1. Enhanced Health Check Endpoint
- **Path**: `/health`
- **Response**: JSON with status, timestamp, and service info
- **Error Handling**: Returns 503 status codes for unhealthy states
- **Token Validation**: Checks if `TELEGRAM_BOT_TOKEN` is available

### 2. Railway Configuration (`railway.json`)
```json
{
  "deploy": {
    "healthcheckPath": "/health",
    "healthcheckTimeout": 60,
    "restartPolicyType": "ON_FAILURE",
    "restartPolicyMaxRetries": 3
  }
}
```

### 3. Docker Configuration
- Port 8080 exposed for health checks
- HTTP server runs on `0.0.0.0:8080`
- Health server starts in background thread

## Testing Your Health Check

### Before Deployment
Run the test script to verify health check works locally:
```bash
python test_health_check.py
```

### Manual Testing
```bash
# Start your bot locally
python main.py

# In another terminal, test the health endpoint
curl http://localhost:8080/health
```

Expected response:
```json
{"status": "healthy", "timestamp": "123456", "service": "telegram-bot"}
```

## Railway Deployment Process

1. **Push to Repository**: Commit all changes
2. **Deploy**: Railway will automatically detect `railway.json`
3. **Health Check**: Railway pings `/health` every 30 seconds
4. **Success**: If health check returns 200, deployment succeeds

## Troubleshooting

### Common Issues
- **503 Response**: Missing `TELEGRAM_BOT_TOKEN` environment variable
- **Timeout**: Health check takes longer than 60 seconds
- **Connection Refused**: Port 8080 not accessible

### Environment Variables Required
- `TELEGRAM_BOT_TOKEN`: Your bot token from BotFather
- `PORT`: Automatically set by Railway (defaults to 8080)

## Health Check Endpoints

| Endpoint | Purpose | Response |
|----------|---------|----------|
| `/health` | Railway health check | JSON status |
| `/` | Root endpoint | Plain text info |
| Other paths | 404 handler | Not Found |

## Monitoring
Railway will automatically:
- Monitor health every 30 seconds
- Restart if health check fails 3 times
- Show health status in Railway dashboard
