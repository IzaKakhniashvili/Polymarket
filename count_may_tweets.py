import csv
from datetime import datetime
import pytz

input_file = "may_tweets_2025.csv"
eastern = pytz.timezone('US/Eastern')

# Define the start date in EDT
start_dt = eastern.localize(datetime(2025, 5, 16, 0, 0, 0))
now = datetime.now(eastern)

print(f"Looking for tweets between: {start_dt} and {now}")

count = 0

def parse_timestamp(ts):
    try:
        dt = datetime.strptime(ts, "%b %d, %I:%M:%S %p EDT")
        dt = dt.replace(year=2025)
        return eastern.localize(dt)
    except Exception as e:
        print(f"Error parsing timestamp: {e}")
        return None

with open(input_file, encoding='utf-8') as f:
    reader = csv.reader(f)
    for row in reader:
        if len(row) < 3:
            continue
        ts = row[-1].strip('"')
        dt = parse_timestamp(ts)
        if dt:
            if start_dt <= dt <= now:
                count += 1
                print(f"Found tweet from {dt}")

print(f"\nTotal tweets from May 16, 2025 onwards: {count}") 