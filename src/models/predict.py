import joblib
from src.features.text_clean import basic_clean

_model = None

def get_model():
global _model
if _model is None:
_model = joblib.load("models/sentiment_model.joblib")
return _model


def proba_positive(texts: list[str]) -> list[float]:
model = get_model()
X = [basic_clean(t) for t in texts]
probs = model.predict_proba(X)[:, 1]
return probs.tolist()