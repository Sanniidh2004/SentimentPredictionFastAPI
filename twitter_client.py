import tweepy
from config import BEARER_TOKEN

def get_twitter_client():
    client = tweepy.Client(
        bearer_token=BEARER_TOKEN,
        wait_on_rate_limit=True
    )
    return client


def fetch_tweets(keyword: str, count: int):
    client = get_twitter_client()

    response = client.search_recent_tweets(
        query=keyword,
        max_results=min(count, 10),  
        tweet_fields=["created_at", "lang"]
    )

    tweet_data = []

    if response.data:
        for tweet in response.data:
            tweet_data.append({
                "text": tweet.text,
                "user": "unknown_user", 
                "created_at": str(tweet.created_at)
            })

    return tweet_data