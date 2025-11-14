import os
import asyncio
import httpx
from datetime import datetime, timezone, timedelta
from typing import List, Dict
from ..crud import save_mention
from ..processing.sentiment import analyze_sentiment
from ..processing.embeddings import get_embedding

NEWSAPI_KEY = os.getenv("NEWSAPI_KEY")
BRAND_KEYWORDS = os.getenv("BRAND_KEYWORDS", "zomato").split(",")
BASE = "https://newsapi.org/v2/everything"

def is_relevant_to_brand(text: str, brand_keywords: List[str]) -> bool:
    """Check if article text is actually relevant to the brand"""
    if not text:
        return False
    
    text_lower = text.lower()
    brand_lower = [kw.lower() for kw in brand_keywords]
    
    # Check if any brand keyword appears in the text
    for keyword in brand_lower:
        if keyword in text_lower:
            return True
    
    return False

async def fetch_news(brand: str) -> List[Dict]:
    if not NEWSAPI_KEY or NEWSAPI_KEY == "your_newsapi_key_here":
        print("NewsAPI key not configured - using mock data")
        return []

    try:
        from_date = (datetime.now(timezone.utc) - timedelta(days=7)).strftime("%Y-%m-%d")

        # Better search query - use quotes for exact phrase matching
        search_query = f'"{brand}" OR "{brand} India" OR "{brand} app" OR "{brand} delivery"'
        
        params = {
            "q": search_query,
            "language": "en",
            "sortBy": "relevancy",  # Changed from publishedAt to relevancy
            "pageSize": 100,  # Get more to filter better
            "from": from_date,
            "apiKey": NEWSAPI_KEY
        }

        async with httpx.AsyncClient(timeout=20) as client:
            r = await client.get(BASE, params=params)

            if r.status_code != 200:
                print(f"NewsAPI error: {r.status_code} - {r.text}")
                return []

            data = r.json()
            articles = data.get("articles", [])
            
            # Filter articles to ensure they're actually about the brand
            brand_keywords = BRAND_KEYWORDS
            filtered_articles = []
            
            for article in articles:
                title = article.get("title", "")
                description = article.get("description", "")
                content = f"{title} {description}".strip()
                
                # Only include if actually mentions the brand
                if is_relevant_to_brand(content, brand_keywords):
                    filtered_articles.append(article)
            
            print(f"NewsAPI: Found {len(articles)} articles, {len(filtered_articles)} relevant to {brand}")
            return filtered_articles[:50]  # Limit to 50 most relevant
    except Exception as e:
        print(f"Error fetching NewsAPI: {e}")
        return []

def get_mock_news_data(brand: str, unique_id: str = "") -> List[Dict]:
    """Generate unique mock data with timestamp-based IDs to prevent duplicates"""
    base_time = datetime.now(timezone.utc)
    unique_suffix = unique_id or str(int(base_time.timestamp()))
    
    return [
        {
            "title": f"{brand} launches new feature for better user experience",
            "description": "Company announces innovative updates to improve customer satisfaction and streamline ordering process.",
            "url": f"https://example.com/news/{brand.lower()}-feature-{unique_suffix}",
            "source": {"name": "Tech News"},
            "publishedAt": base_time.isoformat(),
            "author": "News Reporter"
        },
        {
            "title": f"Customer reviews highlight {brand}'s improved service",
            "description": "Recent surveys show positive feedback from users regarding faster delivery times and quality.",
            "url": f"https://example.com/news/{brand.lower()}-reviews-{unique_suffix}",
            "source": {"name": "Business Daily"},
            "publishedAt": (base_time - timedelta(hours=2)).isoformat(),
            "author": "Business Analyst"
        },
        {
            "title": f"{brand} faces criticism over recent pricing changes",
            "description": "Some users express concerns about increased delivery fees and subscription costs.",
            "url": f"https://example.com/news/{brand.lower()}-pricing-{unique_suffix}",
            "source": {"name": "Consumer Watch"},
            "publishedAt": (base_time - timedelta(hours=5)).isoformat(),
            "author": "Consumer Reporter"
        }
    ]

async def do_fetch_once(broadcaster=None) -> int:
    all_articles = []
    seen_urls = set()  # Track URLs to prevent duplicates

    # Only fetch for the main brand keyword to avoid duplicates
    main_brand = BRAND_KEYWORDS[0] if BRAND_KEYWORDS else "zomato"
    
    try:
        articles = await fetch_news(main_brand)
        
        # If no real articles, don't use mock data (to prevent duplicates)
        if not articles:
            print(f"No relevant articles found for {main_brand} from NewsAPI")
            return 0
        
        # Deduplicate by URL
        for article in articles:
            url = article.get("url")
            if url and url not in seen_urls:
                seen_urls.add(url)
                all_articles.append(article)
                
    except Exception as e:
        print(f"Error fetching news for {main_brand}: {e}")
        return 0

    count = 0
    for article in all_articles:
        try:
            text = (article.get("title", "") + "\n" + (article.get("description") or "")).strip()

            if not text:
                continue

            published_at = None
            if article.get("publishedAt"):
                try:
                    published_at = datetime.fromisoformat(article.get("publishedAt").replace("Z", "+00:00"))
                except:
                    published_at = datetime.now(timezone.utc)
            else:
                published_at = datetime.now(timezone.utc)

            sentiment, score = analyze_sentiment(text)
            embedding = get_embedding(text)

            item = {
                "external_id": article.get("url"),
                "source": "newsapi",
                "text": text,
                "url": article.get("url"),
                "author": article.get("source", {}).get("name") if isinstance(article.get("source"), dict) else str(article.get("author", "Unknown")),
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
                        "source": "newsapi",
                        "text": text[:200],
                        "sentiment": sentiment
                    }
                })

            count += 1
        except Exception as e:
            print(f"Error processing article: {e}")

    return count

async def newsapi_poll_task(broadcaster, interval_seconds: int = 120):
    print("Starting NewsAPI poller...")

    while True:
        try:
            n = await do_fetch_once(broadcaster)
            print(f"Fetched and processed {n} news articles")
        except Exception as e:
            print(f"NewsAPI poll error: {e}")

        await asyncio.sleep(interval_seconds)
