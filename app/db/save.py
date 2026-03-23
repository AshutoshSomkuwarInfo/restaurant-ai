from app.db.database import SessionLocal
from app.db.models import Review, AspectSentiment

def save_analysis(text, analysis):
    db = SessionLocal()

    review = Review(text=text)
    db.add(review)
    db.commit()

    for a, s in analysis.items():
        db.add(AspectSentiment(
            review_id=review.id,
            aspect=a,
            sentiment=s
        ))

    db.commit()
    db.close()