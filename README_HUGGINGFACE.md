# Hugging Face Integration for AI Betting Assistant Bot

This document describes the replacement of OpenAI with Hugging Face models in the Telegram bot.

## Changes Made

### 1. New Dependencies
Added Hugging Face dependencies to `requirements.txt`:
- `transformers` - Hugging Face transformers library
- `torch` - PyTorch for model inference
- `accelerate` - For optimized model loading
- `sentencepiece` - For tokenization
- `protobuf` - Required by transformers

### 2. New Files Created

#### `huggingface_predictor.py`
A new module that replaces OpenAI functionality with Hugging Face models:

**Features:**
- Local model loading with GPU acceleration (if available)
- Fallback to Hugging Face Inference API
- Automatic fallback to heuristic predictions if models fail
- Support for different model types (GPT-style models)

**Key Methods:**
- `predict_match(match_data)` - Generate predictions for matches
- `get_model_status()` - Check model availability and configuration
- `_create_prediction_prompt()` - Create prompts for the model
- `_parse_prediction()` - Parse model responses

### 3. Updated Files

#### `handlers.py`
- Removed OpenAI-dependent imports (`find_value_bets`, `predict_new_matches`)
- Added Hugging Face predictor integration
- Updated `valuebets()` function to use Hugging Face predictions
- Updated `predict()` function with new AI-powered predictions
- Updated notification system to use Hugging Face models
- Enhanced notification messages with AI reasoning

#### `requirements.txt`
- Added Hugging Face dependencies
- Removed joblib dependency (no longer needed)

## Configuration

### Environment Variables

Set these environment variables to configure the Hugging Face integration:

```bash
# Model configuration
HUGGINGFACE_MODEL=microsoft/DialoGPT-medium  # Default model
HUGGINGFACE_API_TOKEN=your_api_token_here    # Optional, for API fallback
USE_LOCAL_MODELS=true                        # Use local models (default: true)

# Existing bot configuration
TELEGRAM_BOT_TOKEN=your_bot_token
STRIPE_API_KEY=your_stripe_key
REDIS_URL=redis://localhost:6379/0
```

### Model Options

The bot supports various Hugging Face models. Some recommended options:

1. **microsoft/DialoGPT-medium** (default) - Good balance of speed and quality
2. **microsoft/DialoGPT-large** - Higher quality, slower inference
3. **gpt2** - Fast, smaller model
4. **EleutherAI/gpt-neo-125M** - Good performance for text generation

## Usage

### Running the Bot

1. Install dependencies:
```bash
cd bot
pip install -r requirements.txt
```

2. Set environment variables (see Configuration section)

3. Run the bot:
```bash
python main.py
```

### Testing the Integration

Run the test script to verify the Hugging Face integration:

```bash
python test_huggingface.py
```

### Bot Commands

The bot now uses Hugging Face AI for predictions:

- `/valuebets` - Get AI-powered value bet recommendations
- `/predict <home_team> <away_team> <sport>` - Get AI prediction for specific match
- `/set_sport <sport>` - Set preferred sport for notifications
- `/set_team <team>` - Set preferred team for notifications
- `/set_notify <type>` - Set notification preferences

### Notification Schedule

- **Automatic Notifications**: Daily digest sent every 24 hours
- **Manual Commands**: Instant responses to user requests
- **Daily Digest**: Top 5 value bets with AI analysis and reasoning

### Notification System

The bot now sends **daily digests** instead of frequent individual notifications:

#### Daily Digest Features:
- **24-Hour Schedule**: Runs once per day to reduce notification spam
- **Personalized Content**: Based on user sport/team preferences
- **Top 5 Bets**: Shows highest confidence predictions
- **Comprehensive Analysis**: Includes AI reasoning and risk assessment
- **Smart Filtering**: Only shows bets above confidence thresholds

#### Manual Commands:
- **Instant Responses**: `/valuebets` and `/predict` work immediately
- **On-Demand Analysis**: Get predictions whenever you want
- **No Limits**: Use as often as needed

## Performance Considerations

### Local Models
- **Pros:** No API costs, faster inference after initial load, privacy
- **Cons:** Higher memory usage, slower initial startup, requires GPU for best performance

### API Models
- **Pros:** Lower memory usage, no local model loading, consistent performance
- **Cons:** API costs, network dependency, rate limits

### Fallback System
The system includes multiple fallback levels:
1. Local Hugging Face model
2. Hugging Face Inference API
3. Simple odds-based heuristic

## Troubleshooting

### Common Issues

1. **Model loading fails:**
   - Check internet connection for model download
   - Ensure sufficient disk space
   - Try a smaller model

2. **CUDA out of memory:**
   - Set `USE_LOCAL_MODELS=false` to use API
   - Use a smaller model
   - Reduce batch size in the predictor

3. **API rate limits:**
   - The system automatically falls back to local models
   - Consider upgrading Hugging Face API plan

### Debug Mode

Enable debug logging by setting:
```bash
export DEBUG=true
```

## Migration from OpenAI

The migration from OpenAI to Hugging Face is transparent to users. The bot commands remain the same, but now use:

- **Hugging Face models** instead of OpenAI GPT models
- **Local inference** instead of API calls (by default)
- **Enhanced reasoning** in predictions
- **Better cost efficiency** (no per-request API costs)

## Future Enhancements

Potential improvements:
1. Model fine-tuning for sports betting
2. Ensemble predictions from multiple models
3. Real-time model updates
4. Custom model training pipeline
5. Advanced prompt engineering 