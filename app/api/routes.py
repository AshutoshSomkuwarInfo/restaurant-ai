from fastapi import APIRouter
from app.services.inference import analyze_review
from app.db.save import save_analysis

router = APIRouter()

@router.post("/analyze")
def analyze(review: str):
    result = analyze_review(review)
    save_analysis(review, result)
    return result