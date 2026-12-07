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

## Struktura

```text
src/news_events/
  schema.py          EventRecord: wspólny format rekordu wydarzenia
  nlp.py             ładowanie modelu pl_core_news_lg
  data.py            wczytanie i czyszczenie polish-news, podział na zdania
  lexicon.py         wczytanie lexicon/triggers.toml
  extraction.py      reguły na drzewie UD: trigger, KTO, CO, gdzie, kiedy
  classification.py  klasyfikacja typu zdania, porównanie reprezentacji i modeli
  embeddings.py      rozszerzenie: Word2Vec na polish-news
  evaluation.py      precision, recall, F1
app/streamlit_app.py   GUI
scripts/               skrypty uruchamiane z linii poleceń (pobieranie danych, trening, ewaluacja)
lexicon/triggers.toml  leksykon triggerów, na start przykłady z treści tematu
annotations/           ręczne oznaczenia, format w annotations/README.md
tests/
```

Moduły w `src/` nie wczytują danych same: ścieżki i obiekty dostają od skryptów lub GUI. Dzięki temu da się je testować bez korpusu i modelu.

`data/` i `models/` są w `.gitignore`. Wszystko, co tam ląduje, musi dać się odtworzyć skryptem z `scripts/`.

## Dane

[WiktorS/polish-news](https://huggingface.co/datasets/WiktorS/polish-news): 248 123 artykuły z tvp.info, kolumny `link`, `title`, `headline`, `content`. Zbiór nie ma etykiet wydarzeń; zbiory do klasyfikacji (1000+ zdań) i do testu relacji (100+ zdań) oznaczamy sami w `annotations/`.

## Stan

| Część | Stan |
| --- | --- |
| Reguły KTO/CO | - |
| Miejsce i czas | - |
| Klasyfikacja | - |
| Word2Vec | - |
| Oznaczenia | - |
| GUI | - |

## Praca w repozytorium

Każda zmiana na osobnej gałęzi i przez pull request do `main`. Merge po zielonym CI i przejrzeniu przez drugą osobę.
