import tomllib
from pathlib import Path

DEFAULT_LEXICON = Path(__file__).resolve().parents[2] / "lexicon" / "triggers.toml"


def load_lexicon(path: Path = DEFAULT_LEXICON) -> dict[str, str]:
    """Zwraca mapę lemat -> typ zdarzenia.

    Lemat przypisany do dwóch typów to błąd w leksykonie, bo typ triggera byłby niejednoznaczny.
    """
    with path.open("rb") as f:
        raw: dict[str, list[str]] = tomllib.load(f)

    lexicon: dict[str, str] = {}
    for event_type, lemmas in raw.items():
        for lemma in lemmas:
            if lemma in lexicon:
                raise ValueError(
                    f"Lemat {lemma!r} występuje w typach {lexicon[lemma]} i {event_type}"
                )
            lexicon[lemma] = event_type
    return lexicon
