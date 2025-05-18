import pandas as pd
import csv

# Read the existing CSV file
df_existing = pd.read_csv('elonmusk.csv')

# Create a list of new tweets
new_tweets = [
    {
        'id': '1920496284835672065',
        'text': 'Mxolod es tviti unda daamatos axalma gashvebam',
        'created_at': 'Thu May 08 15:09:30 +0000 2025'
    },
    {
        'id': '1920492701499244947',
        'text': 'ARAFERI 2',
        'created_at': 'Thu May 08 14:55:15 +0000 2025'
    }
]

# Get existing IDs
existing_ids = set(df_existing['id'].astype(str))

# Filter out tweets that already exist
unique_new_tweets = [tweet for tweet in new_tweets if str(tweet['id']) not in existing_ids]

if unique_new_tweets:
    # Convert new tweets to DataFrame
    df_new = pd.DataFrame(unique_new_tweets)
    
    # Combine the dataframes
    df_combined = pd.concat([df_existing, df_new], ignore_index=True)
    
    # Save to a new CSV file
    df_combined.to_csv('combined_tweets.csv', index=False)
    
    print(f"Original tweets count: {len(df_existing)}")
    print(f"New unique tweets found: {len(unique_new_tweets)}")
    print(f"Final combined tweets count: {len(df_combined)}")
else:
    print("No new tweets to add - all tweets already exist in the file") 