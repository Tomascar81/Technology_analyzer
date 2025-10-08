import streamlit as st
import pandas as pd
from pathlib import Path
from src.config import PROCESSED_DIR
from src.models.predict import proba_positive
from src.recommender.score import recommend
from src.features.aspect_mining import extract_aspects

st.title("Asesor de Compra Tech")

csv_path = PROCESSED_DIR / "reviews_processed.csv"
if csv_path.exists():
    df = pd.read_csv(csv_path)
st.metric("Total reseñas", len(df))
st.bar_chart(df["rating"].value_counts().sort_index())

st.subheader("Simular recomendación")
brand = st.text_input("Marca", "AcmeTech")
model = st.text_input("Modelo", "AcmeTech S-20")
category = st.selectbox("Categoría", sorted(df["category"].unique().tolist()))
price = st.number_input("Precio (USD)", min_value=1.0, value=399.0)

sample = df[df["category"] == category].sample(min(10, len(df)))
peer_prices = sample["price_usd"].tolist()

input_text = st.text_area("Pega 3-5 reseñas del producto (una por línea)")
if st.button("Evaluar"):
    reviews = [t.strip() for t in input_text.split("\n") if t.strip()]
if not reviews:
    st.warning("Agrega al menos una reseña para evaluar.")
else:
    probs = proba_positive(reviews)
    avg_proba = sum(probs) / len(probs)
    aspects = list({a for t in reviews for a in extract_aspects(t)})
    rec = recommend(avg_proba, price, peer_prices, aspects)
st.success(f"Recomendación: {rec.label} (score={rec.score:.2f})")
st.write("Razones:")
for r in rec.reasons:
    st.write("- ", r)
else:
    st.warning("Ejecuta el ETL para generar reviews_processed.csv")