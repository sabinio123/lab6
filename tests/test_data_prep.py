
import pandas as pd
import pytest
import data_prep


def test_load_data_success(tmp_path):
    path = tmp_path / "wine.csv"
    pd.DataFrame({
        "alcohol": [10, 11],
        "target": [0, 1]
    }).to_csv(path, index=False)

    df = data_prep.load_data(path)
    assert len(df) == 2
    assert "target" in df.columns


def test_load_data_file_not_found(tmp_path):
    with pytest.raises(FileNotFoundError):
        data_prep.load_data(tmp_path / "missing.csv")


def test_load_data_empty_file(tmp_path):
    path = tmp_path / "empty.csv"
    pd.DataFrame(columns=["alcohol", "target"]).to_csv(path, index=False)

    with pytest.raises(ValueError, match="pusty"):
        data_prep.load_data(path)


def test_load_data_missing_target(tmp_path):
    path = tmp_path / "wine.csv"
    pd.DataFrame({"alcohol": [10, 11]}).to_csv(path, index=False)

    with pytest.raises(ValueError, match="Brak kolumny docelowej"):
        data_prep.load_data(path)


def test_split_data_success():
    df = pd.DataFrame({
        "alcohol": range(20),
        "target": [0, 1] * 10
    })

    X_train, X_test, y_train, y_test = data_prep.split_data(df)

    assert len(X_train) + len(X_test) == 20
    assert len(X_test) == 4
    assert len(y_train) == len(X_train)
    assert len(y_test) == len(X_test)


def test_split_data_empty_dataframe():
    with pytest.raises(ValueError):
        data_prep.split_data(pd.DataFrame())


def test_split_data_invalid_test_size():
    df = pd.DataFrame({
        "alcohol": range(10),
        "target": [0, 1] * 5
    })

    with pytest.raises(ValueError, match="test_size"):
        data_prep.split_data(df, test_size=1.5)


def test_split_data_missing_target():
    df = pd.DataFrame({"alcohol": range(10)})

    with pytest.raises(ValueError, match="Brak kolumny docelowej"):
        data_prep.split_data(df)
