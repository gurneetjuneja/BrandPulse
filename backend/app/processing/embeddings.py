import os
from sentence_transformers import SentenceTransformer
from typing import List

MODEL_NAME = os.getenv("SENTENCE_TRANSFORMER_MODEL", "all-MiniLM-L6-v2")

_model = None

def _get_model():
    global _model
    if _model is None:
        print(f"Loading sentence transformer model: {MODEL_NAME}")
        _model = SentenceTransformer(MODEL_NAME)
    return _model

def get_embedding(text: str) -> List[float]:
    try:
        if not text or len(text.strip()) == 0:
            return []

        model = _get_model()
        vec = model.encode(text, show_progress_bar=False)
        return vec.tolist()
    except Exception as e:
        print(f"Embedding error: {e}")
        return []
