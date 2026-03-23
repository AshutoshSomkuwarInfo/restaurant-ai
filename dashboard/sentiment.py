from transformers import pipeline

sentiment_pipeline = pipeline("sentiment-analysis")

def predict_sentiment(text):
    return sentiment_pipeline(text, truncation=True)[0]['label']