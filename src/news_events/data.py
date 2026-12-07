from pathlib import Path

import pandas as pd

RAW_CSV = Path(__file__).resolve().parents[2] / "data" / "raw" / "full_data.csv"
COLUMNS = ["link", "title", "headline", "content"]


def load_articles(path: Path = RAW_CSV) -> pd.DataFrame:
    """Wczytuje polish-news bez wierszy z pustą treścią i bez powtórzonych artykułów."""
    df = pd.read_csv(path, usecols=COLUMNS, dtype=str)
    df = df.dropna(subset=["content"])
    df = df[df["content"].str.strip() != ""]
    return df.drop_duplicates(subset=["content"]).reset_index(drop=True)
