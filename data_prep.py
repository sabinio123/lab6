"""Moduł odpowiedzialny wyłącznie za wczytywanie i podział danych."""
import os
import pandas as pd
from dotenv import load_dotenv
from sklearn.model_selection import train_test_split

load_dotenv()
TARGET_COLUMN = os.getenv("TARGET_COLUMN", "target")


def load_data(path):
    """Wczytuje dane z pliku CSV i zwraca DataFrame."""
    if not os.path.exists(path):
        raise FileNotFoundError(f"Nie znaleziono pliku danych: {path}")
    df = pd.read_csv(path)
    if df.empty:
        raise ValueError("Plik danych jest pusty.")
    if TARGET_COLUMN not in df.columns:
        raise ValueError(f"Brak kolumny docelowej: {TARGET_COLUMN}")
    return df


def split_data(df, test_size=0.2, seed=42):
    """Dzieli DataFrame na X_train, X_test, y_train, y_test."""
    if not isinstance(df, pd.DataFrame) or df.empty:
        raise ValueError("Dane wejściowe muszą być niepustym DataFrame.")
    if TARGET_COLUMN not in df.columns:
        raise ValueError(f"Brak kolumny docelowej: {TARGET_COLUMN}")
    if not 0 < float(test_size) < 1:
        raise ValueError("test_size musi należeć do przedziału (0, 1).")

    X = df.drop(columns=[TARGET_COLUMN])
    y = df[TARGET_COLUMN]
    if X.empty or y.isna().any():
        raise ValueError("Dane zawierają puste cechy lub brakujące etykiety.")
    return train_test_split(
        X, y, test_size=float(test_size), random_state=int(seed), stratify=y
    )
