from apify_client import ApifyClient
import pandas as pd
from datetime import datetime
import csv

print("Starting script...")

# Replace with your actual Apify API token
APIFY_API_TOKEN = 'apify_api_6d8pA83aCt4qBagSR1xmONKZDFafYf0OFdXk'

# Initialize the Apify client
client = ApifyClient(APIFY_API_TOKEN)
print("Apify client initialized")

# Replace this with the actor ID or name of the Twitter scraper
ACTOR_ID = 'apidojo/twitter-scraper-lite'

# Set up the actor input
run_input = {
    "searchTerms": [],
    "maxTweets": 10,  # Limit to 10 tweets
    "tweetsFromUsers": ["@Sula07712521"],
    "tweetsMentioningUsers": [],
    "mode": "latest",  # or 'top'
    "proxyConfig": { "useApifyProxy": True },
    "twitterHandles": [
        "Sula07712521"
    ]
}

print("Starting Apify actor...")
# Run the actor and wait for it to finish
run = client.actor(ACTOR_ID).call(run_input=run_input)
print("Apify actor finished running")

# Fetch the results from the default dataset with a limit
dataset = client.dataset(run["defaultDatasetId"])
print("Dataset retrieved")

# Try to read existing CSV file, create new one if it doesn't exist
try:
    print("Attempting to read existing CSV file...")
    # Read the first line to get the headers
    with open('elonmusk.csv', 'r', encoding='utf-8') as f:
        reader = csv.reader(f)
        headers = next(reader)
    
    # Read the existing IDs
    existing_ids = set()
    with open('elonmusk.csv', 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            if 'id' in row:
                existing_ids.add(str(row['id']))
    
    print(f"Found existing CSV file with {len(existing_ids)} tweets")
except FileNotFoundError:
    print("No existing CSV file found, creating new one")
    existing_ids = set()

# List to store new tweets
new_tweets = []

print("\nProcessing tweets...")
# Process each tweet
for item in dataset.iterate_items(limit=run_input["maxTweets"]):
    print(f"\nProcessing tweet: {item.get('id', 'No ID')}")
    tweet_id = str(item['id'])
    
    # Only add if it's a new tweet
    if tweet_id not in existing_ids:
        new_tweet = {
            'id': tweet_id,
            'text': item['text'],
            'created_at': item['createdAt']
        }
        new_tweets.append(new_tweet)
        print(f"New tweet found and added: {item['text'][:50]}...")
    else:
        print("Tweet already exists in file, skipping")

# If we found new tweets, add them to the file
if new_tweets:
    print(f"\nAdding {len(new_tweets)} new tweets to file...")
    # Append new tweets to the existing file
    with open('elonmusk.csv', 'a', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=['id', 'text', 'created_at'])
        if not existing_ids:  # If file is new, write headers
            writer.writeheader()
        writer.writerows(new_tweets)
    print(f"Successfully added {len(new_tweets)} new tweets to the file")
else:
    print("\nNo new tweets found to add")

print("\nScript finished running")
