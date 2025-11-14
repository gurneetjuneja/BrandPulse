from datetime import datetime, timezone
from typing import List, Dict, Any, Optional
from .db import get_supabase
import hashlib
import json

def save_mention(item: Dict[str, Any]) -> Optional[str]:
    try:
        supabase = get_supabase()

        if item.get("external_id"):
            existing = supabase.table("mentions").select("id").eq("external_id", item["external_id"]).limit(1).execute()
            if existing.data and len(existing.data) > 0:
                return existing.data[0]["id"]

        data = {
            "external_id": item.get("external_id"),
            "source": item.get("source"),
            "text": item.get("text"),
            "url": item.get("url"),
            "author": item.get("author"),
            "published_at": item.get("published_at").isoformat() if isinstance(item.get("published_at"), datetime) else item.get("published_at"),
            "sentiment": item.get("sentiment"),
            "sentiment_score": item.get("sentiment_score"),
            "embedding": json.dumps(item.get("embedding")) if item.get("embedding") else None,
            "cluster_id": item.get("cluster_id")
        }

        result = supabase.table("mentions").insert(data).execute()

        if result.data and len(result.data) > 0:
            return result.data[0]["id"]
        return None
    except Exception as e:
        print(f"Error saving mention: {e}")
        return None

def get_recent_mentions(limit: int = 50, source: Optional[str] = None, sentiment: Optional[str] = None) -> List[Dict]:
    try:
        supabase = get_supabase()
        query = supabase.table("mentions").select("*").order("published_at", desc=True).limit(limit)

        if source:
            query = query.eq("source", source)
        if sentiment:
            query = query.eq("sentiment", sentiment)

        result = query.execute()
        return result.data if result.data else []
    except Exception as e:
        print(f"Error fetching mentions: {e}")
        return []

def get_stats() -> Dict[str, Any]:
    try:
        supabase = get_supabase()

        all_mentions = supabase.table("mentions").select("sentiment").execute()
        mentions = all_mentions.data if all_mentions.data else []

        sentiment_counts = {"positive": 0, "neutral": 0, "negative": 0}
        for m in mentions:
            sentiment = m.get("sentiment", "neutral")
            if sentiment in sentiment_counts:
                sentiment_counts[sentiment] += 1

        return {
            "total": len(mentions),
            "sentiment_counts": sentiment_counts
        }
    except Exception as e:
        print(f"Error fetching stats: {e}")
        return {"total": 0, "sentiment_counts": {"positive": 0, "neutral": 0, "negative": 0}}

def create_alert(brand: str, metric: str, value: float, notes: str = "") -> Optional[str]:
    try:
        supabase = get_supabase()

        data = {
            "brand": brand,
            "metric": metric,
            "value": value,
            "notes": notes
        }

        result = supabase.table("alerts").insert(data).execute()

        if result.data and len(result.data) > 0:
            return result.data[0]["id"]
        return None
    except Exception as e:
        print(f"Error creating alert: {e}")
        return None

def get_alerts(limit: int = 50) -> List[Dict]:
    try:
        supabase = get_supabase()
        result = supabase.table("alerts").select("*").order("created_at", desc=True).limit(limit).execute()
        return result.data if result.data else []
    except Exception as e:
        print(f"Error fetching alerts: {e}")
        return []

def get_clusters() -> List[Dict]:
    try:
        supabase = get_supabase()
        result = supabase.table("mentions").select("cluster_id, text").not_.is_("cluster_id", "null").execute()

        mentions = result.data if result.data else []

        clusters_dict = {}
        for m in mentions:
            cluster_id = m.get("cluster_id")
            if cluster_id not in clusters_dict:
                clusters_dict[cluster_id] = []
            clusters_dict[cluster_id].append(m.get("text", ""))

        clusters = []
        for cluster_id, texts in clusters_dict.items():
            clusters.append({
                "cluster_id": cluster_id,
                "count": len(texts),
                "sample_texts": texts[:5]
            })

        return clusters
    except Exception as e:
        print(f"Error fetching clusters: {e}")
        return []

def update_mention_cluster(mention_id: str, cluster_id: int) -> bool:
    try:
        supabase = get_supabase()
        result = supabase.table("mentions").update({"cluster_id": cluster_id}).eq("id", mention_id).execute()
        return True
    except Exception as e:
        print(f"Error updating cluster: {e}")
        return False
