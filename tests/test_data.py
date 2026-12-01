from pathlib import Path
import pandas as pd

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "orders.csv"


def test_file_exists_and_not_empty():
    assert DATA_PATH.exists(), "Файл с данными не найден"
    df = pd.read_csv(DATA_PATH)
    assert not df.empty, "Таблица данных пустая"


def test_required_columns_and_no_nulls():
    df = pd.read_csv(DATA_PATH)
    expected_cols = {"order_id", "amount", "currency"}
    assert expected_cols.issubset(df.columns), f"Нет нужных колонок: {expected_cols - set(df.columns)}"
    assert df["order_id"].notna().all(), "Есть пустые order_id"
    assert df["amount"].notna().all(), "Есть пустые amount"


def test_amount_is_positive():
    df = pd.read_csv(DATA_PATH)
    invalid = df[df["amount"] <= 0]
    assert invalid.empty, f"Найдены некорректные суммы (<= 0):\n{invalid}"