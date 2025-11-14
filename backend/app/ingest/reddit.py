import os
import asyncio
from datetime import datetime, timezone, timedelta
from typing import List, Dict
from ..crud import save_mention
from ..processing.sentiment import analyze_sentiment
from ..processing.embeddings import get_embedding

REDDIT_CLIENT_ID = os.getenv("REDDIT_CLIENT_ID")
REDDIT_CLIENT_SECRET = os.getenv("REDDIT_CLIENT_SECRET")
REDDIT_USER_AGENT = os.getenv("REDDIT_USER_AGENT", "brandpulse_demo")
BRAND_KEYWORDS = os.getenv("BRAND_KEYWORDS", "zomato").split(",")

_reddit = None

def _get_reddit():
    global _reddit
    if _reddit is None:
        try:
            import praw
            if REDDIT_CLIENT_ID and REDDIT_CLIENT_ID != "your_reddit_client_id":
                _reddit = praw.Reddit(
                    client_id=REDDIT_CLIENT_ID,
                    client_secret=REDDIT_CLIENT_SECRET,
                    user_agent=REDDIT_USER_AGENT
                )
                print("Reddit client initialized")
            else:
                print("Reddit credentials not configured")
                _reddit = "mock"
        except Exception as e:
            print(f"Error initializing Reddit client: {e}")
            _reddit = "mock"
    return _reddit

def get_mock_reddit_data(brand: str, unique_id: str = "") -> List[Dict]:
    """Generate unique mock data with timestamp-based IDs to prevent duplicates"""
    base_time = datetime.now(timezone.utc)
    unique_suffix = unique_id or str(int(base_time.timestamp()))
    
    return [
        {
            "id": f"mock_reddit_1_{brand}_{unique_suffix}",
            "title": f"Anyone else loving the new {brand} app update?",
            "selftext": "The new UI is so much better! Ordering is faster and the recommendations are actually good.",
            "author": "happyuser123",
            "created_utc": base_time.timestamp(),
            "permalink": f"/r/food/comments/mock1_{unique_suffix}/{brand.lower()}_update/"
        },
        {
            "id": f"mock_reddit_2_{brand}_{unique_suffix}",
            "title": f"{brand} delivery was terrible today",
            "selftext": "Order arrived cold and 45 minutes late. Customer service was unhelpful.",
            "author": "frustratedcustomer",
            "created_utc": (base_time - timedelta(hours=3)).timestamp(),
            "permalink": f"/r/india/comments/mock2_{unique_suffix}/{brand.lower()}_delivery/"
        },
        {
            "id": f"mock_reddit_3_{brand}_{unique_suffix}",
            "title": f"PSA: {brand} has great deals this weekend",
            "selftext": "Just noticed they're running 40% off on select restaurants. Worth checking out!",
            "author": "dealfinder99",
            "created_utc": (base_time - timedelta(hours=6)).timestamp(),
            "permalink": f"/r/india/comments/mock3_{unique_suffix}/{brand.lower()}_deals/"
        }
    ]

async def reddit_search_once(broadcaster=None, limit: int = 30) -> int:
    reddit = _get_reddit()

    hits = 0
    seen_ids = set()  # Track IDs to prevent duplicates

    # Only use main brand keyword to avoid duplicates
    main_brand = BRAND_KEYWORDS[0] if BRAND_KEYWORDS else "zomato"
    
    try:
        if reddit == "mock":
            # Don't use mock data if we have real API - prevents duplicates
            print("Reddit: Using mock data (no API key configured)")
            return 0
        else:
            submissions = list(reddit.subreddit("all").search(main_brand, limit=limit))

            for submission in submissions:
                try:
                    if isinstance(submission, dict):
                        text = (submission.get("title", "") + "\n" + submission.get("selftext", "")).strip()
                        published_at = datetime.fromtimestamp(submission.get("created_utc"), tz=timezone.utc)
                        external_id = f"reddit_{submission.get('id')}"
                        author = submission.get("author", "unknown")
                        url = f"https://reddit.com{submission.get('permalink')}"
                    else:
                        text = (submission.title or "") + "\n" + (submission.selftext or "")
                        published_at = datetime.fromtimestamp(submission.created_utc, tz=timezone.utc)
                        external_id = f"reddit_{submission.id}"
                        author = str(submission.author)
                        url = f"https://reddit.com{submission.permalink}"

                    if not text.strip():
                        continue
                    
                    # Skip if we've already seen this ID
                    if external_id in seen_ids:
                        continue
                    seen_ids.add(external_id)
                    
                    # Ensure the post is actually about the brand
                    text_lower = text.lower()
                    brand_lower = main_brand.lower()
                    if brand_lower not in text_lower:
                        continue  # Skip if brand not mentioned

                    sentiment, score = analyze_sentiment(text)
                    embedding = get_embedding(text)

                    item = {
                        "external_id": external_id,
                        "source": "reddit",
                        "text": text,
                        "url": url,
                        "author": author,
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
                                "source": "reddit",
                                "text": text[:200],
                                "sentiment": sentiment
                            }
                        })

                    hits += 1
                except Exception as e:
                    print(f"Error processing Reddit submission: {e}")

    except Exception as e:
        print(f"Reddit search error for {main_brand}: {e}")

    return hits

async def reddit_poll_task(broadcaster, interval_seconds: int = 150):
    print("Starting Reddit poller...")

    while True:
        try:
            n = await reddit_search_once(broadcaster)
            print(f"Fetched and processed {n} Reddit posts")
        except Exception as e:
            print(f"Reddit poll error: {e}")

        await asyncio.sleep(interval_seconds)
