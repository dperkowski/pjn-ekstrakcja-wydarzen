"""Sprawdza, czy pakiet i zależności się instalują. Testy funkcji dopisujemy obok tego pliku."""

import importlib

import pytest

MODULES = [
    "news_events.schema",
    "news_events.nlp",
    "news_events.data",
    "news_events.lexicon",
    "news_events.extraction",
    "news_events.classification",
    "news_events.embeddings",
    "news_events.evaluation",
]


@pytest.mark.parametrize("name", MODULES)
def test_module_imports(name):
    importlib.import_module(name)
