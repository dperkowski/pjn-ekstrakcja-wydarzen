from dataclasses import dataclass


@dataclass(frozen=True)
class EventRecord:
    """Jeden rekord wydarzenia wyciągnięty ze zdania."""

    event_type: str
    trigger: str
    who: str | None = None
    what: str | None = None
    where: str | None = None
    when: str | None = None
    sentence: str = ""
