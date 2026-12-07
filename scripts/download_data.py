"""Pobiera korpus polish-news (624 MB) do data/raw/.

Uruchomienie: uv run python scripts/download_data.py
"""

from pathlib import Path

from huggingface_hub import hf_hub_download

RAW_DIR = Path(__file__).resolve().parents[1] / "data" / "raw"

if __name__ == "__main__":
    path = hf_hub_download(
        repo_id="WiktorS/polish-news",
        filename="full_data.csv",
        repo_type="dataset",
        local_dir=RAW_DIR,
    )
    print(path)
