"""Klasyfikacja typu wydarzenia w zdaniu (z klasą BRAK_ZDARZENIA).

Tu trafiają kolejne reprezentacje zdań do porównania: fastText, własny Word2Vec,
embeddingi zdań. Każdą porównujemy z baseline'em w tej samej walidacji krzyżowej.
"""

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

NO_EVENT = "BRAK_ZDARZENIA"


def make_tfidf_baseline() -> Pipeline:
    return Pipeline(
        [
            ("tfidf", TfidfVectorizer(ngram_range=(1, 2), min_df=2, sublinear_tf=True)),
            ("clf", LogisticRegression(max_iter=1000, class_weight="balanced")),
        ]
    )
