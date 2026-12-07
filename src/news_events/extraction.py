"""Ekstrakcja rekordów wydarzeń z drzewa zależności Universal Dependencies.

Wersja startowa obsługuje trigger, KTO i CO. Miejsce i czas (NER, `obl` z przyimkiem)
są do dopisania.
"""

from spacy.tokens import Doc, Span, Token

from news_events.schema import EventRecord

# Kolejność ma znaczenie: bierzemy pierwszą relację z listy, która występuje przy triggerze.
WHO_DEPS = ("nsubj", "obl:agent")
WHAT_DEPS = ("obj", "nsubj:pass", "obl")


def _is_prepositional_modifier(token: Token) -> bool:
    return token.dep_ == "nmod" and any(child.dep_ == "case" for child in token.children)


def _phrase(token: Token) -> str:
    """Fraza rozwinięta od głowy, np. „halę magazynową”, a nie samo „halę”.

    Pomija przyimek na początku („przez napastnika” -> „napastnika”) i przyimkowe określenia
    głowy („halę magazynową w Poznaniu” -> „halę magazynową”), które zwykle są miejscem lub
    czasem, a nie częścią uczestnika.
    """
    excluded = {
        t.i for child in token.children if _is_prepositional_modifier(child) for t in child.subtree
    }
    tokens = [t for t in token.subtree if t.i not in excluded]
    while tokens[0] is not token and tokens[0].dep_ == "case":
        tokens.pop(0)
    return "".join(t.text_with_ws for t in tokens).strip()


def _is_trigger_form(token: Token) -> bool:
    """Czasownik albo imiesłów bierny: model taguje „został pobity” jako ADJ z aux:pass."""
    if token.pos_ == "VERB":
        return True
    return token.pos_ == "ADJ" and any(child.dep_ == "aux:pass" for child in token.children)


def _first_child(head: Token, deps: tuple[str, ...]) -> Token | None:
    for dep in deps:
        for child in head.children:
            if child.dep_ == dep:
                return child
    return None


def extract_from_sentence(sent: Span, lexicon: dict[str, str]) -> list[EventRecord]:
    records = []
    for token in sent:
        event_type = lexicon.get(token.lemma_.lower())
        if event_type is None or not _is_trigger_form(token):
            continue
        who = _first_child(token, WHO_DEPS)
        what = _first_child(token, WHAT_DEPS)
        records.append(
            EventRecord(
                event_type=event_type,
                trigger=token.text,
                who=_phrase(who) if who is not None else None,
                what=_phrase(what) if what is not None else None,
                sentence=sent.text,
            )
        )
    return records


def extract_events(doc: Doc, lexicon: dict[str, str]) -> list[EventRecord]:
    return [record for sent in doc.sents for record in extract_from_sentence(sent, lexicon)]
