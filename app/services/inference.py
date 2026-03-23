from dashboard.aspect import extract_aspects
from dashboard.sentiment import predict_sentiment

def analyze_review(review):
    aspects = extract_aspects(review)

    results = {}
    for aspect in aspects:
        results[aspect] = predict_sentiment(review)

    return results