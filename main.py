import sys
import os
import logging
import threading
from http.server import HTTPServer, BaseHTTPRequestHandler
from telegram.ext import ApplicationBuilder, CommandHandler

# Add current directory to Python path
sys.path.append(os.path.dirname(__file__))

from handlers import start, valuebets, predict, set_sport, set_team, set_notify, start_notification_engine, pay, unlock, horse, link, unlink, status, help_command

# Running in standalone mode (Railway deployment)
logging.info("Running in standalone mode")

logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)

BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')
if not BOT_TOKEN:
    raise ValueError('TELEGRAM_BOT_TOKEN environment variable is not set. Please set it before running the bot.')

# Health check server
class HealthHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/health':
            try:
                # Basic health check - verify bot token is available
                if BOT_TOKEN:
                    self.send_response(200)
                    self.send_header('Content-type', 'application/json')
                    self.send_header('Cache-Control', 'no-cache')
                    self.end_headers()
                    response = {
                        "status": "healthy",
                        "timestamp": str(threading.current_thread().ident),
                        "service": "telegram-bot"
                    }
                    self.wfile.write(str(response).replace("'", '"').encode())
                else:
                    self.send_response(503)
                    self.send_header('Content-type', 'application/json')
                    self.end_headers()
                    self.wfile.write(b'{"status": "unhealthy", "error": "missing_token"}')
            except Exception as e:
                self.send_response(503)
                self.send_header('Content-type', 'application/json')
                self.end_headers()
                error_response = f'{{"status": "unhealthy", "error": "{str(e)}"}}'
                self.wfile.write(error_response.encode())
        elif self.path == '/':
            # Root path redirect to health
            self.send_response(200)
            self.send_header('Content-type', 'text/plain')
            self.end_headers()
            self.wfile.write(b'AI Betting Bot - Health check available at /health')
        else:
            self.send_response(404)
            self.send_header('Content-type', 'text/plain')
            self.end_headers()
            self.wfile.write(b'Not Found')
    
    def log_message(self, format, *args):
        pass  # Suppress health check logs

def start_health_server():
    port = int(os.getenv('PORT', 8080))
    server = HTTPServer(('0.0.0.0', port), HealthHandler)
    logging.info(f"Health check server starting on port {port}")
    try:
        server.serve_forever()
    except Exception as e:
        logging.error(f"Health server error: {e}")
        raise

if __name__ == '__main__':
    try:
        # Log bot startup
        logging.info("FREE AI Betting Bot starting up")
        
        # Start health check server in background
        health_thread = threading.Thread(target=start_health_server, daemon=True)
        health_thread.start()
        logging.info("Health check server started")
        
        start_notification_engine(BOT_TOKEN)
        app = ApplicationBuilder().token(BOT_TOKEN).build()
        app.add_handler(CommandHandler('start', start))
        app.add_handler(CommandHandler('valuebets', valuebets))
        app.add_handler(CommandHandler('predict', predict))
        app.add_handler(CommandHandler('set_sport', set_sport))
        app.add_handler(CommandHandler('set_team', set_team))
        app.add_handler(CommandHandler('set_notify', set_notify))
        app.add_handler(CommandHandler('pay', pay))
        app.add_handler(CommandHandler('unlock', unlock))
        app.add_handler(CommandHandler('horse', horse))
        app.add_handler(CommandHandler('link', link))
        app.add_handler(CommandHandler('unlink', unlink))
        app.add_handler(CommandHandler('status', status))
        app.add_handler(CommandHandler('help', help_command))
        
        logging.info("Bot handlers registered, starting polling...")
        app.run_polling()
        
    except Exception as e:
        logging.error(f"Bot startup failed: {e}")
        raise