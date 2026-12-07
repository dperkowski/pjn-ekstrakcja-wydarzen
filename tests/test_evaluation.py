import pytest

from news_events.evaluation import prf


def test_partial_match():
    result = prf(gold={1, 2, 3, 4}, predicted={1, 2, 5})
    assert result.precision == pytest.approx(2 / 3)
    assert result.recall == pytest.approx(1 / 2)
    assert result.f1 == pytest.approx(4 / 7)


def test_no_predictions_is_not_perfect():
    assert prf(gold={1}, predicted=set()).f1 == 0.0
