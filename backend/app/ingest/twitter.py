"""
Twitter/X API Integration (Optional - Requires Paid API Access)

NOTE: Twitter/X API now requires paid subscription ($100/month minimum)
This file is provided as a template for when you have API access.

To use:
1. Get Twitter API access from https://developer.twitter.com/
2. Add TWITTER_BEARER_TOKEN to .env
3. Uncomment the import in main.py
"""

import os
import asyncio
import httpx
from datetime import datetime, timezone, timedelta
from typing import List, Dict
from ..crud import save_mention
from ..processing.sentiment import analyze_sentiment
from ..processing.embeddings import get_embedding

TWITTER_BEARER_TOKEN = os.getenv("TWITTER_BEARER_TOKEN")
BRAND_KEYWORDS = os.getenv("BRAND_KEYWORDS", "zomato").split(",")

BASE_URL = "https://api.twitter.com/2"

def is_relevant_to_brand(text: str, brand_keywords: List[str]) -> bool:
    """Check if tweet is relevant to the brand"""
    if not text:
        return False
    
    text_lower = text.lower()
    for keyword in brand_keywords:
        if keyword.lower() in text_lower:
            return True
    return False

async def fetch_tweets(brand: str) -> List[Dict]:
    """Fetch tweets mentioning the brand using Twitter API v2"""
    if not TWITTER_BEARER_TOKEN or TWITTER_BEARER_TOKEN == "your_twitter_bearer_token":
        print("Twitter API: Bearer token not configured")
        return []
    
    try:
        # Twitter API v2 search endpoint
        headers = {
            "Authorization": f"Bearer {TWITTER_BEARER_TOKEN}"
        }
        
        # Search for tweets mentioning the brand
        query = f"{brand} -is:retweet lang:en"  # Exclude retweets, English only
        params = {
            "query": query,
            "max_results": 50,
            "tweet.fields": "created_at,author_id,public_metrics",
            "expansions": "author_id"
        }
        
        async with httpx.AsyncClient(timeout=20) as client:
            r = await client.get(
                f"{BASE_URL}/tweets/search/recent",
                headers=headers,
                params=params
            )
            
            if r.status_code != 200:
                print(f"Twitter API error: {r.status_code} - {r.text}")
                return []
            
            data = r.json()
            tweets = data.get("data", [])
            
            # Filter to ensure relevance
            filtered_tweets = []
            for tweet in tweets:
                text = tweet.get("text", "")
                if is_relevant_to_brand(text, BRAND_KEYWORDS):
                    filtered_tweets.append(tweet)
            
            print(f"Twitter: Found {len(tweets)} tweets, {len(filtered_tweets)} relevant to {brand}")
            return filtered_tweets
            
    except Exception as e:
        print(f"Error fetching Twitter API: {e}")
        return []

async def twitter_search_once(broadcaster=None) -> int:
    """Search Twitter once and save mentions"""
    if not TWITTER_BEARER_TOKEN:
        return 0
    
    hits = 0
    seen_ids = set()
    
    main_brand = BRAND_KEYWORDS[0] if BRAND_KEYWORDS else "zomato"
    
    try:
        tweets = await fetch_tweets(main_brand)
        
        for tweet in tweets:
            try:
                tweet_id = tweet.get("id")
                if tweet_id in seen_ids:
                    continue
                seen_ids.add(tweet_id)
                
                text = tweet.get("text", "")
                if not text.strip():
                    continue
                
                # Parse created_at
                published_at = datetime.now(timezone.utc)
                if tweet.get("created_at"):
                    try:
                        published_at = datetime.fromisoformat(tweet["created_at"].replace("Z", "+00:00"))
                    except:
                        pass
                
                # Process sentiment and embedding
                sentiment, score = analyze_sentiment(text)
                embedding = get_embedding(text)
                
                item = {
                    "external_id": f"twitter_{tweet_id}",
                    "source": "twitter",
                    "text": text,
                    "url": f"https://twitter.com/i/web/status/{tweet_id}",
                    "author": f"user_{tweet.get('author_id', 'unknown')}",
                    "published_at": published_at,
                    "sentiment": sentiment,
                    "sentiment_score": score,
                    "embedding": embedding,
                    "cluster_id": None
                }
                
                mention_id = save_mention(item)
                
                if mention_id and broadcaster:
                    await broadcaster.push({
                        "type": "mention",
                        "payload": {
                            "id": mention_id,
                            "source": "twitter",
                            "text": text[:200],
                            "sentiment": sentiment
                        }
                    })
                
                hits += 1
            except Exception as e:
                print(f"Error processing tweet: {e}")
                
    except Exception as e:
        print(f"Twitter search error: {e}")
    
    return hits

async def twitter_poll_task(broadcaster, interval_seconds: int = 180):
    """Background task to poll Twitter periodically"""
    if not TWITTER_BEARER_TOKEN:
        print("Twitter API: Skipping (no bearer token configured)")
        return
    
    print("Starting Twitter poller...")
    
    while True:
        try:
            n = await twitter_search_once(broadcaster)
            if n > 0:
                print(f"Fetched and processed {n} tweets")
        except Exception as e:
            print(f"Twitter poll error: {e}")
        
        await asyncio.sleep(interval_seconds)

