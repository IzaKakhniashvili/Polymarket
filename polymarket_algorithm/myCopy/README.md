# Elon Musk Tweet Prediction System - Complete Copy

This is a complete copy of the tweet fetching, reformatting, and prediction system for Elon Musk's Twitter activity.

## 🎯 What This System Does

1. **Fetches tweets** from Elon Musk's Twitter account using Apify API
2. **Reformats tweet data** into a standardized timestamp format
3. **Analyzes patterns** in Elon's tweeting behavior (hourly, daily, weekly patterns)
4. **Predicts future tweet counts** based on historical patterns and trends

## 📁 Directory Structure

```
myCopy/
├── src/
│   ├── __main__.py                     # Main entry point
│   ├── __init__.py                     # Package init
│   ├── constants.py                    # Configuration and API tokens
│   ├── utils/
│   │   └── file_utils.py              # File path utilities
│   ├── apify/                         # Tweet fetching system
│   │   ├── get_elon_tweets.py         # Main tweet fetching script
│   │   ├── models/
│   │   │   └── tweet_getter.py        # Core tweet fetching class
│   │   └── utils/
│   │       └── timestamp_handler.py   # Timestamp conversion utilities
│   ├── formating_tweet_data/          # Data reformatting
│   │   ├── fixDates.py               # Main date formatting script
│   │   ├── formatByDay.py            # Daily aggregation
│   │   └── secondFixDates.py         # Secondary date fixing
│   ├── algos/elon_tweet_predictor/    # Prediction system
│   │   ├── main.py                   # Main predictor entry point
│   │   ├── data_loader.py            # Data loading and preprocessing
│   │   ├── pattern_analyzer.py       # Pattern analysis (CORE INTELLIGENCE)
│   │   ├── predictor.py              # Main predictor wrapper
│   │   ├── evaluator.py              # Prediction accuracy evaluation
│   │   ├── visualizer.py             # Data visualization
│   │   └── predictor/                # Prediction modules
│   │       ├── base_predictor.py     # Base predictor class
│   │       ├── daily_predictor.py    # Daily prediction logic
│   │       ├── hourly_predictor.py   # Hourly prediction logic
│   │       ├── utils.py              # Prediction utilities
│   │       └── logging_utils.py      # Logging configuration
│   └── data/                         # Data storage
│       └── elonmusk_daily_counts.csv # Sample daily counts data
├── requirements.txt                   # Python dependencies
└── README.md                         # This file
```

## 🚀 Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure API Tokens

Edit `src/constants.py` and add your Apify API token:

```python
APIFY_TOKEN = "your_apify_token_here"
```

### 3. Fetch Tweets

```bash
# Fetch latest 100 tweets
python -m src.apify.get_elon_tweets --max-tweets 100 --add-to-db

# Fetch incrementally (only new tweets)
python -m src.apify.get_elon_tweets --max-tweets 50 --add-to-db --auto-since-id
```

### 4. Reformat Tweet Data

```bash
# Convert timestamps to standardized format
python src/formating_tweet_data/fixDates.py

# Create daily aggregation
python src/formating_tweet_data/formatByDay.py
```

### 5. Make Predictions

```bash
# Predict for next 7 days
python -m src.algos.elon_tweet_predictor.main

# Predict for specific date
python -m src.algos.elon_tweet_predictor.main --date 2024-12-31

# Predict for next 12 hours
python -m src.algos.elon_tweet_predictor.main --next-hours 12

# Generate visualizations
python -m src.algos.elon_tweet_predictor.main --plot --precision
```

## 🔧 Key Components Explained

### Tweet Fetching (`src/apify/`)
- **`get_elon_tweets.py`**: Command-line interface for fetching tweets
- **`models/tweet_getter.py`**: Core class that handles API communication
- **Features**: Incremental fetching, deduplication, multiple timestamp formats

### Data Reformatting (`src/formating_tweet_data/`)
- **`fixDates.py`**: **MOST IMPORTANT** - Converts Twitter timestamps
  - Input: `"Apr 8, 10:06:20 AM EDT"`
  - Output: `"2024:04:08:10:06:20"`
- **`formatByDay.py`**: Creates daily tweet count summaries
- **`secondFixDates.py`**: Backup reformatter for edge cases

### Prediction System (`src/algos/elon_tweet_predictor/`)
- **`pattern_analyzer.py`**: **CORE INTELLIGENCE** - Analyzes tweeting patterns
  - Hourly rates (24-hour patterns)
  - Daily averages by weekday
  - Recent trend analysis
- **`daily_predictor.py`**: Predicts tweets for full days
- **`hourly_predictor.py`**: Predicts tweets for specific hours
- **`evaluator.py`**: Tests prediction accuracy
- **`visualizer.py`**: Creates charts and graphs

## 📊 Data Flow

```
1. Raw Tweets (API) → 2. Reformatted Data → 3. Pattern Analysis → 4. Predictions
   
   elonmusk.csv  →  elonmusk_reformatted.csv  →  Pattern Models  →  Future Counts
```

## 🎛️ Command Line Options

### Tweet Fetching
```bash
python -m src.apify.get_elon_tweets [OPTIONS]

--max-tweets N          # Number of tweets to fetch
--add-to-db             # Add to existing database
--auto-since-id         # Only fetch new tweets
--incremental           # Smart batch sizing
--use-client            # Use Apify client library
```

### Predictions
```bash
python -m src.algos.elon_tweet_predictor.main [OPTIONS]

--date YYYY-MM-DD       # Predict for specific date
--days N                # Predict for N days
--hours H1,H2,H3        # Predict for specific hours only
--next-hours N          # Predict for next N hours
--plot                  # Generate visualizations
--precision             # Evaluate accuracy
--verbose LEVEL         # Control output detail
```

## 🔍 Understanding the Algorithms

### Pattern Analysis
The system analyzes:
- **Hourly patterns**: When does Elon tweet most? (e.g., 9 AM, 2 PM, 11 PM)
- **Daily patterns**: Which days is he most active? (weekdays vs weekends)
- **Recent trends**: Is he tweeting more or less lately?
- **Combined patterns**: Weekday+hour combinations

### Prediction Logic
1. **Load historical data** from reformatted CSV
2. **Calculate base rates** for each hour/day combination
3. **Apply trend adjustments** based on recent activity
4. **Generate predictions** for target timeframe
5. **Validate accuracy** against historical data

### Example Output
```
Prediction results:
From 2024-05-25 to 2024-06-01
Expected tweets: 42.3

Day-by-day breakdown:
- 2024-05-25 (Saturday): 5.2 tweets
- 2024-05-26 (Sunday): 4.8 tweets
- 2024-05-27 (Monday): 6.1 tweets
- 2024-05-28 (Tuesday): 6.3 tweets
- 2024-05-29 (Wednesday): 6.2 tweets
- 2024-05-30 (Thursday): 6.4 tweets
- 2024-05-31 (Friday): 7.3 tweets
```

## 🛠️ Customization

### For Other Twitter Users
1. Change `DEFAULT_TWITTER_HANDLE` in `constants.py`
2. Update file paths in formatting scripts
3. Adjust pattern analysis for different behaviors

### For Different Prediction Timeframes
1. Modify prediction logic in `daily_predictor.py` or `hourly_predictor.py`
2. Adjust trend calculation windows
3. Add new prediction modes

### For Different Data Sources
1. Implement new fetching methods in `apify/models/`
2. Update timestamp parsing in `formating_tweet_data/`
3. Ensure data format compatibility

## 📈 Performance Tips

1. **Use incremental fetching** to avoid API limits
2. **Cache reformatted data** to speed up predictions
3. **Adjust batch sizes** based on API response times
4. **Use specific hours** for targeted predictions

## 🐛 Troubleshooting

### Common Issues
1. **API Token Missing**: Add your Apify token to `constants.py`
2. **Import Errors**: Ensure all `__init__.py` files exist
3. **Date Format Errors**: Check timestamp format in raw data
4. **Missing Data**: Verify CSV files exist in `src/data/`

### Debug Mode
```bash
# Enable debug output
python -m src.apify.get_elon_tweets --debug
python -m src.algos.elon_tweet_predictor.main --verbose DEBUG
```

## 📝 License & Usage

This is a copy of the original polymarket algorithm system. Use responsibly and respect Twitter's API terms of service.

---

**Ready to predict the future of Elon's tweets!** 🚀🐦 