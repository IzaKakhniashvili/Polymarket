from apify_client import ApifyClient

# Replace with your actual Apify API token
APIFY_API_TOKEN = 'apify_api_6d8pA83aCt4qBagSR1xmONKZDFafYf0OFdXk'

# Initialize the Apify client
client = ApifyClient(APIFY_API_TOKEN)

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

# Run the actor and wait for it to finish
run = client.actor(ACTOR_ID).call(run_input=run_input)

# Fetch the results from the default dataset with a limit
dataset = client.dataset(run["defaultDatasetId"])
tweets = []

# Use iterate_items() with a limit
for item in dataset.iterate_items(limit=run_input["maxTweets"]):
    tweets.append(item["full_text"])
    print(f"Tweet {len(tweets)}: {item['full_text']}")

print(f"\nRetrieved {len(tweets)} tweets")
