import spacy
from spacy.language import Language

MODEL_NAME = "pl_core_news_lg"


def load_nlp() -> Language:
    try:
        return spacy.load(MODEL_NAME)
    except OSError as e:
        raise RuntimeError(
            f"Brak modelu {MODEL_NAME}. Zainstaluj go poleceniem: uv sync --extra model"
        ) from e
