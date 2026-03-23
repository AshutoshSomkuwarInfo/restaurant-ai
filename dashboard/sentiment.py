from transformers import pipeline

sentiment_pipeline = pipeline(
    "sentiment-analysis",
    model="cardiffnlp/twitter-roberta-base-sentiment"
)

def predict_sentiment(text):
    result = sentiment_pipeline(
        text,
        truncation=True,
        max_length=512   # 🔥 THIS FIXES EVERYTHING
    )[0]['label']

    mapping = {
        "LABEL_0": "NEGATIVE",
        "LABEL_1": "NEUTRAL",
        "LABEL_2": "POSITIVE"
    }

    return mapping.get(result, result)