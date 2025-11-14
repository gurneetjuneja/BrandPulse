import os
import asyncio
import feedparser
from datetime import datetime, timezone
from typing import List, Dict
from ..crud import save_mention
from ..processing.sentiment import analyze_sentiment
from ..processing.embeddings import get_embedding

BRAND_KEYWORDS = os.getenv("BRAND_KEYWORDS", "zomato").split(",")

# RSS Feeds for brand monitoring
RSS_FEEDS = [
    # Google News RSS (Zomato)
    "https://news.google.com/rss/search?q=zomato&hl=en&gl=IN&ceid=IN:en",
    # Tech news
    "https://techcrunch.com/feed/",
    "https://www.theverge.com/rss/index.xml",
    # Business news (India)
    "https://economictimes.indiatimes.com/rssfeedsdefault.cms",
    "https://www.business-standard.com/rss/home_page_top_stories.rss",
    # General news
    "https://timesofindia.indiatimes.com/rssfeedsdefault.cms",
]

def is_relevant_to_brand(text: str, brand_keywords: List[str]) -> bool:
    """Check if RSS entry is relevant to the brand"""
    if not text:
        return False
    
    text_lower = text.lower()
    for keyword in brand_keywords:
        if keyword.lower() in text_lower:
            return True
    return False

async def poll_rss_once(broadcaster=None) -> int:
    """Poll RSS feeds and save relevant mentions"""
    hits = 0
    seen_urls = set()  # Prevent duplicates
    
    main_brand = BRAND_KEYWORDS[0] if BRAND_KEYWORDS else "zomato"
    
    for feed_url in RSS_FEEDS:
        try:
            # Parse RSS feed
            feed = feedparser.parse(feed_url)
            
            if not feed.entries:
                continue
            
            for entry in feed.entries[:20]:  # Limit to 20 per feed
                try:
                    title = entry.get("title", "")
                    summary = entry.get("summary", "") or entry.get("description", "")
                    text = f"{title}\n{summary}".strip()
                    
                    if not text:
                        continue
                    
                    # Check if relevant to brand
                    if not is_relevant_to_brand(text, BRAND_KEYWORDS):
                        continue
                    
                    # Get URL
                    url = entry.get("link") or entry.get("id")
                    if not url:
                        continue
                    
                    # Skip duplicates
                    if url in seen_urls:
                        continue
                    seen_urls.add(url)
                    
                    # Parse published date
                    published_at = datetime.now(timezone.utc)
                    if hasattr(entry, "published_parsed") and entry.published_parsed:
                        try:
                            published_at = datetime(*entry.published_parsed[:6], tzinfo=timezone.utc)
                        except:
                            pass
                    
                    # Process sentiment and embedding
                    sentiment, score = analyze_sentiment(text)
                    embedding = get_embedding(text)
                    
                    item = {
                        "external_id": url,
                        "source": "rss",
                        "text": text,
                        "url": url,
                        "author": entry.get("author", "Unknown"),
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
                                "source": "rss",
                                "text": text[:200],
                                "sentiment": sentiment
                            }
                        })
                    
                    hits += 1
                except Exception as e:
                    print(f"Error processing RSS entry: {e}")
                    continue
                    
        except Exception as e:
            print(f"RSS feed error for {feed_url}: {e}")
            continue
    
    return hits

async def rss_poll_task(broadcaster, interval_seconds: int = 300):
    """Background task to poll RSS feeds periodically"""
    print("Starting RSS poller...")
    
    # Wait a bit before first poll
    await asyncio.sleep(30)
    
    while True:
        try:
            n = await poll_rss_once(broadcaster)
            if n > 0:
                print(f"Fetched and processed {n} RSS entries")
        except Exception as e:
            print(f"RSS poll error: {e}")
        
        await asyncio.sleep(interval_seconds)

