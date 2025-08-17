#!/bin/bash
# Complete deployment script for Google Cloud Platform

echo "🚀 Starting complete bot deployment..."

# Create bot directory
mkdir -p /home/ubuntu/bot_free
cd /home/ubuntu/bot_free

# Create .env file
cat > .env << 'EOF'
TELEGRAM_BOT_TOKEN=7547532653:AAGVqLgGjO72jcGzCp9g713wfsVmgT2O1
GOOGLE_CLOUD_PROJECT=core-result-465921-b5
WHOP_API_KEY=d9drLMGx_dSjTltYLzSGgRzavmu1tDokRg2V33wEd-4
WHOP_APP_ID=app_WRG6juS3HpRNlX
WHOP_AGENT_USER_ID=user_SQe9QpotDBM2q
WHOP_COMPANY_ID=biz_xqBaUGetqnE8d2
HUGGINGFACE_MODEL=microsoft/DialoGPT-medium
USE_LOCAL_MODELS=true
DEBUG=false
EOF

# Create requirements file
cat > requirements.txt << 'EOF'
python-telegram-bot==20.7
pandas==2.1.4
joblib==1.3.2
requests==2.31.0
python-dotenv==1.0.0
transformers==4.36.2
torch==2.1.2
accelerate==0.25.0
sentencepiece==0.1.99
protobuf==4.25.1
beautifulsoup4==4.12.2
lxml==4.9.3
redis==5.0.1
psutil==5.9.6
google-cloud-logging==3.8.0
google-cloud-monitoring==2.16.0
EOF

# Install system dependencies
sudo apt-get update
sudo apt-get install -y python3 python3-pip python3-venv git curl

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install Python packages
pip install --upgrade pip
pip install -r requirements.txt

# Create systemd service
sudo tee /etc/systemd/system/free-betting-bot.service > /dev/null << 'EOF'
[Unit]
Description=FREE AI Betting Assistant Bot
After=network.target

[Service]
Type=simple
User=ubuntu
WorkingDirectory=/home/ubuntu/bot_free
Environment=PATH=/home/ubuntu/bot_free/venv/bin
ExecStart=/home/ubuntu/bot_free/venv/bin/python main.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
EOF

# Set permissions
sudo chown -R ubuntu:ubuntu /home/ubuntu/bot_free

# Enable and start service
sudo systemctl daemon-reload
sudo systemctl enable free-betting-bot

echo "✅ Deployment script completed!"
echo "📋 Next steps:"
echo "1. Upload your Python files (main.py, handlers.py, etc.)"
echo "2. Run: sudo systemctl start free-betting-bot"
echo "3. Check status: sudo systemctl status free-betting-bot"
echo "4. View logs: sudo journalctl -u free-betting-bot -f"
