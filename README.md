# Ekstrakcja wydarzeń z newsów

Projekt z Przetwarzania języka naturalnego (WI PB, II stopień, semestr 2). Z polskich artykułów prasowych budujemy rekordy wydarzeń: typ zdarzenia, trigger, kto, co, gdzie, kiedy.

Zespół: Aleksandra Masiejczyk, Jakub Mirończuk, Daniel Perkowski, Weronika Sosnowska.

## Uruchomienie

Potrzebny jest [uv](https://docs.astral.sh/uv/). Python 3.12 uv pobierze sam.

```powershell
uv sync --extra model                       # zależności i model pl_core_news_lg (574 MB)
uv run python scripts/download_data.py      # korpus polish-news do data/raw/ (624 MB)
uv run streamlit run app/streamlit_app.py   # GUI
```

Testy i lint, te same co w CI:

```powershell
uv run pytest
uv run ruff check .
uv run ruff format --check .
```

Testy nie potrzebują modelu spaCy ani korpusu: reguły ekstrakcji sprawdzamy na ręcznie zbudowanych drzewach zależności.

## Struktura

```text
src/news_events/
  schema.py          EventRecord: wspólny format wyniku
  lexicon.py         wczytanie lexicon/triggers.toml (lemat -> typ)
  nlp.py             ładowanie pl_core_news_lg
  extraction.py      reguły UD: trigger, KTO (nsubj, obl:agent), CO (obj, nsubj:pass, obl)
  classification.py  klasyfikacja typu zdania, baseline TF-IDF + regresja logistyczna
  embeddings.py      rozszerzenie: Word2Vec na polish-news, kandydaci na triggery
  evaluation.py      precision, recall, F1 dla pól KTO/CO
  data.py            wczytanie i czyszczenie polish-news
app/streamlit_app.py GUI: artykuł -> tabela rekordów + drzewa zależności (displaCy)
scripts/             skrypty uruchamiane z linii poleceń (pobieranie danych, trening, ewaluacja)
lexicon/triggers.toml  leksykon triggerów, edytowany przez zespół
annotations/         ręczne oznaczenia (opis formatu w annotations/README.md)
tests/
```

Kod w `src/` nie czyta danych sam z siebie: dostaje ścieżki i obiekty od skryptów lub GUI. Dzięki temu moduły da się testować bez korpusu i modelu.

`data/` i `models/` są w `.gitignore`. Wszystko, co tam ląduje, musi dać się odtworzyć skryptem z `scripts/`.

## Dane

[WiktorS/polish-news](https://huggingface.co/datasets/WiktorS/polish-news): 248 123 artykuły z tvp.info, kolumny `link`, `title`, `headline`, `content`. Zbiór nie ma etykiet wydarzeń; zbiory do klasyfikacji (1000+ zdań) i do testu relacji (100+ zdań) oznaczamy sami w `annotations/`.

## Stan

| Część | Stan |
| --- | --- |
| Reguły KTO/CO | wersja startowa z testami; na 5 przykładach z tematu 4 rekordy zgodne, w „Złodziej ukradł portfel pasażerowi” CO = „portfel pasażerowi”, bo parser podpina celownik pod rzeczownik |
| Miejsce i czas | do zrobienia (NER `placeName`/`date`, `obl` z przyimkiem) |
| Klasyfikacja | baseline bez eksperymentów |
| Word2Vec | funkcje treningu i kandydatów, bez skryptu treningowego |
| Oznaczenia | puste szablony CSV |
| GUI | tabela rekordów i drzewa zależności, typ tylko z leksykonu |

## Praca w repozytorium

Każda zmiana na osobnej gałęzi i przez pull request do `main`. Merge po zielonym CI i przejrzeniu przez drugą osobę.
