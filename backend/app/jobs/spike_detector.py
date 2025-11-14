from datetime import datetime, timezone, timedelta
from typing import Dict
from ..db import get_supabase
from ..crud import create_alert
import numpy as np

def detect_spike(brand: str = "zomato", window_hours: int = 24, threshold_multiplier: float = 2.0) -> Dict:
    try:
        supabase = get_supabase()

        now = datetime.now(timezone.utc)
        start_time = now - timedelta(hours=48)

        result = supabase.table("mentions").select("published_at").gte("published_at", start_time.isoformat()).execute()

        mentions = result.data if result.data else []

        if not mentions:
            return {"status": "no_data"}

        hourly_counts = {}
        for mention in mentions:
            try:
                pub_at = datetime.fromisoformat(mention["published_at"].replace("Z", "+00:00"))
                hour_key = pub_at.replace(minute=0, second=0, microsecond=0)
                hourly_counts[hour_key] = hourly_counts.get(hour_key, 0) + 1
            except Exception as e:
                print(f"Error parsing timestamp: {e}")
                continue

        if not hourly_counts:
            return {"status": "no_data"}

        sorted_hours = sorted(hourly_counts.items())
        counts = [count for _, count in sorted_hours]

        last_24_counts = counts[-24:] if len(counts) >= 24 else counts

        if not last_24_counts:
            return {"status": "no_data"}

        mean = np.mean(last_24_counts)
        std = np.std(last_24_counts)
        latest = counts[-1]

        if mean == 0:
            ratio = float('inf') if latest > 0 else 1.0
        else:
            ratio = latest / mean

        is_spike = (latest > mean * threshold_multiplier) or (latest > mean + 3 * std)

        if is_spike:
            note = f"Spike detected. Latest: {latest} mentions/hour, Mean: {mean:.2f}, Std: {std:.2f}, Ratio: {ratio:.2f}x"

            alert_id = create_alert(
                brand=brand,
                metric="mentions_per_hour",
                value=float(latest),
                notes=note
            )

            return {
                "status": "spike",
                "alert_id": alert_id,
                "note": note,
                "latest": latest,
                "mean": mean,
                "std": std
            }

        return {
            "status": "ok",
            "latest": latest,
            "mean": mean,
            "std": std
        }

    except Exception as e:
        print(f"Spike detection error: {e}")
        return {"status": "error", "message": str(e)}
