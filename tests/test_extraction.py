"""Testy reguł na ręcznie zbudowanych drzewach zależności, bez modelu spaCy.

Drzewa odwzorowują parsowanie pl_core_news_lg 3.8.0 dla przykładów z treści tematu.
"""

import spacy
from spacy.tokens import Doc

from news_events.extraction import extract_events

VOCAB = spacy.blank("pl").vocab


def parsed(rows: list[tuple[str, str, str, int, str]]) -> Doc:
    """rows: (forma, lemat, POS, indeks głowy, relacja)."""
    words, lemmas, pos, heads, deps = map(list, zip(*rows, strict=True))
    return Doc(VOCAB, words=words, lemmas=lemmas, pos=pos, heads=heads, deps=deps)


def test_active_voice_who_and_what():
    doc = parsed(
        [
            ("Napastnik", "napastnik", "NOUN", 1, "nsubj"),
            ("pobił", "pobić", "VERB", 1, "ROOT"),
            ("ochroniarza", "ochroniarz", "NOUN", 1, "obj"),
            ("przed", "przed", "ADP", 4, "case"),
            ("klubem", "klub", "NOUN", 1, "obl"),
            (".", ".", "PUNCT", 1, "punct"),
        ]
    )
    [record] = extract_events(doc, {"pobić": "PRZESTEPSTWO"})
    assert (record.event_type, record.trigger, record.who, record.what) == (
        "PRZESTEPSTWO",
        "pobił",
        "Napastnik",
        "ochroniarza",
    )


def test_what_is_expanded_from_head_without_prepositional_modifier():
    # Model podpina „w Poznaniu” pod „halę” (nmod), nie pod czasownik.
    doc = parsed(
        [
            ("Pożar", "pożar", "NOUN", 1, "nsubj"),
            ("zniszczył", "zniszczyć", "VERB", 1, "ROOT"),
            ("halę", "hala", "NOUN", 1, "obj"),
            ("magazynową", "magazynowy", "ADJ", 2, "amod"),
            ("w", "w", "ADP", 5, "case"),
            ("Poznaniu", "Poznań", "PROPN", 2, "nmod"),
            (".", ".", "PUNCT", 1, "punct"),
        ]
    )
    [record] = extract_events(doc, {"zniszczyć": "KATASTROFA"})
    assert record.what == "halę magazynową"


def test_passive_voice_agent_is_who_and_subject_is_what():
    doc = parsed(
        [
            ("Ochroniarz", "ochroniarz", "NOUN", 2, "nsubj:pass"),
            ("został", "zostać", "AUX", 2, "aux:pass"),
            ("pobity", "pobić", "ADJ", 2, "ROOT"),
            ("przez", "przez", "ADP", 4, "case"),
            ("napastnika", "napastnik", "NOUN", 2, "obl:agent"),
            (".", ".", "PUNCT", 2, "punct"),
        ]
    )
    [record] = extract_events(doc, {"pobić": "PRZESTEPSTWO"})
    assert (record.who, record.what) == ("napastnika", "Ochroniarz")


def test_lemma_outside_lexicon_gives_no_record():
    doc = parsed(
        [
            ("Minister", "minister", "NOUN", 1, "nsubj"),
            ("przemawiał", "przemawiać", "VERB", 1, "ROOT"),
            (".", ".", "PUNCT", 1, "punct"),
        ]
    )
    assert extract_events(doc, {"pobić": "PRZESTEPSTWO"}) == []
