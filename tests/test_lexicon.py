import pytest

from news_events.lexicon import load_lexicon


def test_repository_lexicon_loads():
    lexicon = load_lexicon()
    assert lexicon["pobić"] == "PRZESTEPSTWO"


def test_lemma_in_two_types_is_rejected(tmp_path):
    path = tmp_path / "triggers.toml"
    path.write_text('A = ["zatrzymać"]\nB = ["zatrzymać"]\n', encoding="utf-8")
    with pytest.raises(ValueError, match="zatrzymać"):
        load_lexicon(path)
