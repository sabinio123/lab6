"""Moduł treningowy: przygotowanie danych, trening i zapis modelu."""
import os
import joblib
from dotenv import load_dotenv
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from data_prep import load_data, split_data

load_dotenv()
DATA_PATH = os.getenv("DATA_PATH", "data/wine.csv")
TEST_SIZE = float(os.getenv("TEST_SIZE", "0.2"))
RANDOM_SEED = int(os.getenv("RANDOM_SEED", "42"))
MAX_ITER = int(os.getenv("MAX_ITER", "2000"))
MODEL_PATH = os.getenv("MODEL_PATH", "models/model.joblib")


def main():
    df = load_data(DATA_PATH)
    X_train, X_test, y_train, y_test = split_data(df, TEST_SIZE, RANDOM_SEED)

    model = Pipeline([
        ("scaler", StandardScaler()),
        ("classifier", LogisticRegression(
            max_iter=MAX_ITER, random_state=RANDOM_SEED
        ))
    ])
    model.fit(X_train, y_train)

    os.makedirs(os.path.dirname(MODEL_PATH) or ".", exist_ok=True)
    joblib.dump(model, MODEL_PATH)
    print(f"Model zapisano do: {MODEL_PATH}")
    print(f"Liczba próbek treningowych: {len(X_train)}")
    print(f"Liczba próbek testowych: {len(X_test)}")


if __name__ == "__main__":
    main()
