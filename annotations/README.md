# Oznaczenia ręczne

Pliki CSV w UTF-8, separator przecinek. Każda osoba dopisuje wiersze ze swoim `annotator`, żeby dało się sprawdzić zgodność i podział pracy.

## `event_types.csv`: klasyfikacja typu wydarzenia (cel: 1000+ zdań)

| Kolumna | Zawartość |
| --- | --- |
| `sentence_id` | `<indeks artykułu>-<numer zdania>` |
| `sentence` | treść zdania |
| `label` | typ z `lexicon/triggers.toml` albo `BRAK_ZDARZENIA` |
| `annotator` | inicjały osoby |

## `relations_test.csv`: zbiór testowy relacji (cel: 100+ zdań)

| Kolumna | Zawartość |
| --- | --- |
| `sentence_id`, `sentence`, `annotator` | jak wyżej |
| `event_type` | typ wydarzenia |
| `trigger` | forma czasownika w zdaniu |
| `who`, `what` | pełne frazy, np. `halę magazynową` |
| `where`, `when` | pełne frazy lub puste |

Zdanie z dwoma wydarzeniami ma dwa wiersze z tym samym `sentence_id`.

Ekstrakcji nie dopasowujemy do zbioru testowego: osoba pisząca reguły nie oznacza go w całości sama.
