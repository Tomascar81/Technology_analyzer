import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.metrics import classification_report
import joblib
from src.config import PROCESSED_DIR


def main():
    df = pd.read_csv(PROCESSED_DIR / "reviews_processed.csv")
    X = df["text_clean"].values
    y = (df["rating"] >= 4).astype(int).values # pos(1) vs no-pos(0)

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.4, random_state=42)

    pipe = Pipeline([
    ("tfidf", TfidfVectorizer(max_features=6000, ngram_range=(1,2))),
    ("clf", LogisticRegression(max_iter=300)),
    ])

    pipe.fit(X_train, y_train)
    y_pred = pipe.predict(X_test)
    print(classification_report(y_test, y_pred))

    joblib.dump(pipe, "models/sentiment_model.joblib")
    print("Modelo guardado en models/sentiment_model.joblib")


if __name__ == "__main__":
    main()