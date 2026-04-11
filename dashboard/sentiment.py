import os

from transformers import pipeline

# Project root = parent of dashboard/
_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
# Prefer MODEL_PATH env, else <root>/sentiment_model if trained locally
_DEFAULT_LOCAL = os.path.join(_ROOT, "sentiment_model")
_MODEL_SPEC = os.environ.get("MODEL_PATH", _DEFAULT_LOCAL)

# Use our fine-tuned checkpoint when present (config.json written by save_pretrained)
def _resolve_model():
    if os.path.isfile(os.path.join(_MODEL_SPEC, "config.json")):
        return _MODEL_SPEC
    return "cardiffnlp/twitter-roberta-base-sentiment"


_MODEL_ID = _resolve_model()

sentiment_pipeline = pipeline(
    "sentiment-analysis",
    model=_MODEL_ID,
    tokenizer=_MODEL_ID,
)


def _normalize_label(raw: str) -> str:
    """Map HF label strings to POSITIVE / NEUTRAL / NEGATIVE."""
    if raw in ("POSITIVE", "NEUTRAL", "NEGATIVE"):
        return raw
    legacy = {
        "LABEL_0": "NEGATIVE",
        "LABEL_1": "NEUTRAL",
        "LABEL_2": "POSITIVE",
    }
    return legacy.get(raw, raw)


def predict_sentiment(text: str) -> str:
    out = sentiment_pipeline(
        text,
        truncation=True,
        max_length=512,
    )[0]
    return _normalize_label(out["label"])
