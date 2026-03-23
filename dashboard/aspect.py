ASPECTS = ["food", "service", "ambience", "price", "hygiene", "delivery"]

def extract_aspects(text):
    return [a for a in ASPECTS if a in text.lower()]