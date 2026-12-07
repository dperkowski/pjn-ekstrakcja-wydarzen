"""Rozszerzenie: Word2Vec na korpusie polish-news.

Model służy do rozszerzania leksykonu triggerów i jako reprezentacja zdań w klasyfikacji.
"""

from collections.abc import Iterable

from gensim.models import Word2Vec


def train_word2vec(sentences: Iterable[list[str]], *, sg: int = 0, seed: int = 42) -> Word2Vec:
    """Trenuje Word2Vec na zdaniach podanych jako listy lematów. sg=0 to CBoW, sg=1 skip-gram."""
    return Word2Vec(
        sentences=sentences,
        vector_size=100,
        window=5,
        min_count=5,
        sg=sg,
        seed=seed,
        workers=4,
    )


def trigger_candidates(model: Word2Vec, seeds: list[str], topn: int = 20) -> list[str]:
    """Najbliżsi sąsiedzi triggerów startowych. Wynik wymaga ręcznej weryfikacji."""
    known = [s for s in seeds if s in model.wv]
    if not known:
        return []
    return [word for word, _ in model.wv.most_similar(positive=known, topn=topn)]
