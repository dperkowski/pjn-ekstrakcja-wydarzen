from dataclasses import dataclass


@dataclass(frozen=True)
class PRF:
    precision: float
    recall: float
    f1: float


def prf(gold: set, predicted: set) -> PRF:
    """Precision, recall i F1 dla zbiorów elementów, np. par (id zdania, fraza KTO).

    Dla pustego zbioru przewidywań precision wynosi 0, a dla pustego zbioru wzorcowego recall 0,
    żeby brak wyników nie wyglądał na wynik idealny.
    """
    tp = len(gold & predicted)
    precision = tp / len(predicted) if predicted else 0.0
    recall = tp / len(gold) if gold else 0.0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    return PRF(precision, recall, f1)
