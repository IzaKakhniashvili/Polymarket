import sys
import csv
from datetime import datetime, timedelta
import pytz

# Usage: python count_tweets_by_week.py <day_of_may>
# Example: python count_tweets_by_week.py 16

if len(sys.argv) != 2:
    print("Usage: python count_tweets_by_week.py <day_of_may>")
    sys.exit(1)

try:
    start_day = int(sys.argv[1])
    if not (1 <= start_day <= 31):
        raise ValueError
except ValueError:
    print("Please provide a valid day number (1-31)")
    sys.exit(1)

csv_file = "may_tweets_2025.csv"
eastern = pytz.timezone('US/Eastern')

# Define the start and end dates in EDT
start_dt = eastern.localize(datetime(2025, 5, start_day, 0, 0, 0))
end_dt = eastern.localize(datetime(2025, 5, 18, 23, 59, 59))

print(f"Looking for tweets between: {start_dt} and {end_dt}")

tweets = []  # Store tweets to sort them later

def parse_timestamp(ts):
    try:
        dt = datetime.strptime(ts, "%b %d, %I:%M:%S %p EDT")
        dt = dt.replace(year=2025)
        return eastern.localize(dt)
    except Exception as e:
        print(f"Error parsing timestamp: {e}")
        return None

# Collect tweets within the date range
with open(csv_file, encoding='utf-8') as f:
    reader = csv.reader(f)
    for row in reader:
        if len(row) < 3:
            continue
        ts = row[-1].strip('"')
        dt = parse_timestamp(ts)
        if dt and start_dt <= dt <= end_dt:
            tweets.append(dt)

# Sort tweets chronologically
tweets.sort()

# Count tweets by day
tweets_by_day = {}
for tweet in tweets:
    day = tweet.strftime('%Y-%m-%d')
    if day not in tweets_by_day:
        tweets_by_day[day] = 0
    tweets_by_day[day] += 1

# Print tweets chronologically with day counts
current_day = None
for tweet in tweets:
    day = tweet.strftime('%Y-%m-%d')
    if day != current_day:
        if current_day is not None:
            print(f"Day total: {tweets_by_day[current_day]} tweets")
        print(f"\n=== {day} ===")
        current_day = day
    print(f"Found tweet at {tweet.strftime('%H:%M:%S')}")

if current_day is not None:
    print(f"Day total: {tweets_by_day[current_day]} tweets")

print("\nSummary:")
for day, count in sorted(tweets_by_day.items()):
    print(f"{day}: {count} tweets")

total_tweets = len(tweets)
print(f"\nTotal tweets from May {start_day} to May 18: {total_tweets}") 