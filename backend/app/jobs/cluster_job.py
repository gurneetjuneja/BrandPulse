import json
from typing import List, Dict
from ..db import get_supabase
from sklearn.cluster import KMeans
import numpy as np

def run_clustering(k: int = 6) -> Dict[str, any]:
    try:
        supabase = get_supabase()

        result = supabase.table("mentions").select("id, embedding").not_.is_("embedding", "null").execute()

        mentions = result.data if result.data else []

        if len(mentions) < k:
            return {"status": "not_enough", "n": len(mentions), "required": k}

        embeddings = []
        ids = []

        for mention in mentions:
            try:
                emb_data = mention.get("embedding")

                if isinstance(emb_data, str):
                    emb = json.loads(emb_data)
                elif isinstance(emb_data, list):
                    emb = emb_data
                else:
                    continue

                if emb and len(emb) > 0:
                    embeddings.append(emb)
                    ids.append(mention["id"])
            except Exception as e:
                print(f"Error parsing embedding: {e}")
                continue

        if len(embeddings) < k:
            return {"status": "not_enough", "n": len(embeddings), "required": k}

        X = np.array(embeddings)

        km = KMeans(n_clusters=k, random_state=42, n_init=10)
        labels = km.fit_predict(X)

        for mention_id, label in zip(ids, labels):
            try:
                supabase.table("mentions").update({"cluster_id": int(label)}).eq("id", mention_id).execute()
            except Exception as e:
                print(f"Error updating cluster for {mention_id}: {e}")

        return {
            "status": "ok",
            "clusters": int(max(labels) + 1),
            "processed": len(ids)
        }

    except Exception as e:
        print(f"Clustering error: {e}")
        return {"status": "error", "message": str(e)}
