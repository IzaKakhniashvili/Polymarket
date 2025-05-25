import os
import pandas as pd
from datetime import datetime
from apify_client import ApifyClient
from dotenv import load_dotenv
import pytz

# Load environment variables
load_dotenv()

# Test print to verify API key is loaded
api_key = os.getenv('APIFY_API_KEY')
print(f"API Key loaded: {'Yes' if api_key else 'No'}")

class TweetFetcher:
    def __init__(self):
        self.apify_api_key = os.getenv('APIFY_API_KEY')
        if not self.apify_api_key:
            raise ValueError("APIFY_API_KEY not found in environment variables")
        self.client = ApifyClient(self.apify_api_key)
        self.csv_file = "elonmusk (3).csv"

    def get_existing_tweet_ids(self):
        try:
            existing_df = pd.read_csv(self.csv_file, on_bad_lines='skip', header=None, names=["tweet_id", "text", "timestamp"])
            return set(str(x) for x in existing_df['tweet_id'].tolist())
        except Exception as e:
            print(f"Warning: Could not read existing CSV file: {str(e)}")
            print("Starting with a fresh CSV file...")
            return set()

    def short_text(self, text):
        if not text:
            return ""
        # Remove URLs for short preview
        text = ' '.join(word for word in text.split() if not word.startswith('http'))
        # Truncate if too long
        if len(text) > 80:
            text = text[:77] + "..."
        return text

    def fetch_tweets(self, limit):
        run_input = {
            "searchTerms": [],
            "maxTweets": limit,
            "maxItems": limit,
            "tweetsFromUsers": ["@elonmusk"],
            "tweetsMentioningUsers": [],
            "mode": "latest",
            "proxyConfig": { "useApifyProxy": True },
            "twitterHandles": ["elonmusk"]
        }
        run = self.client.actor("apidojo/twitter-scraper-lite").call(run_input=run_input)
        tweets = []
        for item in self.client.dataset(run["defaultDatasetId"]).iterate_items():
            tweet_id = str(item.get('id'))
            text = item.get('full_text') or item.get('text') or "NO TEXT"
            # Keep retweets as 'RT @...' (no REPOST:)
            if text and text.startswith('RT @'):
                text = self.short_text(text)
            # Handle replies
            elif text and text.strip().startswith('@'):
                reply_text = self.short_text(text)
                text = f"REPLY: {reply_text}"
            else:
                text = self.short_text(text)
            # Format timestamp
            timestamp = item.get('createdAt') or item.get('created_at') or item.get('date') or item.get('timestamp')
            print(f"DEBUG: Raw timestamp for tweet {tweet_id}: {timestamp}")
            if not timestamp or timestamp == "None":
                timestamp = "NO TIME"
            else:
                try:
                    dt = datetime.strptime(timestamp, "%a %b %d %H:%M:%S %z %Y")
                    dt_edt = dt.astimezone(pytz.timezone("US/Eastern"))
                    timestamp = dt_edt.strftime("%b %d, %I:%M:%S %p EDT")
                except Exception as e:
                    timestamp = str(timestamp)
            tweets.append({
                'tweet_id': tweet_id,
                'text': text,
                'timestamp': timestamp
            })
        return tweets[:limit]

    def find_new_tweets(self):
        existing_ids = self.get_existing_tweet_ids()
        check_limits = [40, 80, 100]
        for limit in check_limits:
            print(f"\nChecking {limit} tweets...")
            fetched_tweets = self.fetch_tweets(limit)
            print(f"Fetched {len(fetched_tweets)} tweets from API.")
            current_new = []
            found_overlap = False
            for tweet in fetched_tweets:
                if tweet['tweet_id'] not in existing_ids:
                    current_new.append(tweet)
                else:
                    print(f"Found overlap at tweet {len(current_new) + 1}")
                    found_overlap = True
                    break
            if found_overlap or len(fetched_tweets) < limit:
                print(f"Adding {len(current_new)} new tweets (before overlap or end of available tweets).")
                return current_new
            else:
                print(f"All {limit} tweets are new, checking more...")
        print(f"\nFinal number of new tweets to add: {len(current_new)}")
        return current_new

    def append_new_tweets(self, new_tweets):
        if not new_tweets:
            print("No new tweets to add!")
            return
        # Append to CSV without removing old data
        with open(self.csv_file, 'a', encoding='utf-8', newline='') as f:
            for tweet in new_tweets:
                tweet_id = tweet["tweet_id"]
                text = tweet["text"].replace('"', '""')
                timestamp = tweet["timestamp"]
                row = f'"{tweet_id}","{text}","{timestamp}"\n'
                f.write(row)
        print(f"\nAdded {len(new_tweets)} new tweets to {self.csv_file}")


def main():
    try:
        fetcher = TweetFetcher()
        new_tweets = fetcher.find_new_tweets()
        fetcher.append_new_tweets(new_tweets)
        print("\nSuccessfully updated tweets!")
    except Exception as e:
        print(f"Error: {str(e)}")

if __name__ == "__main__":
    main() 