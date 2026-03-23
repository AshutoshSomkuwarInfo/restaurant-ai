from bertopic import BERTopic
from sklearn.feature_extraction.text import CountVectorizer

# Remove common words
vectorizer_model = CountVectorizer(stop_words="english")

topic_model = BERTopic(vectorizer_model=vectorizer_model)

def extract_topics(reviews):
    topics, _ = topic_model.fit_transform(reviews)
    return topic_model.get_topic_info()