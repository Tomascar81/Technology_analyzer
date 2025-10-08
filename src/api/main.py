from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Optional
from src.models.predict import proba_positive
from src.recommender.score import recommend
from src.features.aspect_mining import extract_aspects

app = FastAPI(title="Tech Purchase Advisor API")

class ReviewIn(BaseModel):
text: str

class ProductIn(BaseModel):
brand: str
model: str
category: str
price_usd: float
reviews: List[ReviewIn]
peer_prices: Optional[List[float]] = None

class RecOut(BaseModel):
label: str
score: float
reasons: List[str]

@app.post("/recommend", response_model=RecOut)
async def recommend_product(p: ProductIn):
texts = [r.text for r in p.reviews]
probas = proba_positive(texts) if texts else [0.5]
avg_proba = sum(probas) / len(probas)
aspects = []
for t in texts:
aspects.extend(extract_aspects(t))
rec = recommend(avg_proba, p.price_usd, p.peer_prices, list(set(aspects)))
return RecOut(label=rec.label, score=rec.score, reasons=rec.reasons)

@app.get("/")
async def root():
return {"status": "ok"}