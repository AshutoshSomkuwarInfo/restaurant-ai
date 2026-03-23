from app.db.database import SessionLocal
from app.db.models import AspectSentiment

def get_data():
    db = SessionLocal()
    data = db.query(AspectSentiment.aspect, AspectSentiment.sentiment).all()
    db.close()
    return data