"""Moduł ewaluacyjny: odczyt modelu, ocena i zapis metryk."""
import os
import joblib
from dotenv import load_dotenv
from sklearn.metrics import accuracy_score, classification_report
from data_prep import load_data, split_data

load_dotenv()
DATA_PATH = os.getenv("DATA_PATH", "data/wine.csv")
TEST_SIZE = float(os.getenv("TEST_SIZE", "0.2"))
RANDOM_SEED = int(os.getenv("RANDOM_SEED", "42"))
MODEL_PATH = os.getenv("MODEL_PATH", "models/model.joblib")
RESULTS_PATH = os.getenv("RESULTS_PATH", "wyniki.txt")


def main():
    if not os.path.exists(MODEL_PATH):
        raise FileNotFoundError(
            f"Nie znaleziono modelu: {MODEL_PATH}. Najpierw uruchom python train.py"
        )

    df = load_data(DATA_PATH)
    _, X_test, _, y_test = split_data(df, TEST_SIZE, RANDOM_SEED)
    model = joblib.load(MODEL_PATH)
    predictions = model.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)
    report = classification_report(y_test, predictions, zero_division=0)
    output = (
        f"ACCURACY: {accuracy:.4f}\n\n"
        f"CLASSIFICATION REPORT:\n{report}"
    )

    with open(RESULTS_PATH, "w", encoding="utf-8") as file:
        file.write(output)
    print(output)
    print(f"\nWyniki zapisano do: {RESULTS_PATH}")


if __name__ == "__main__":
    main()
