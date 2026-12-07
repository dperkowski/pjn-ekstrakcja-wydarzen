"""GUI: wklejony artykuł -> tabela rekordów wydarzeń i drzewa zależności.

Uruchomienie: uv run streamlit run app/streamlit_app.py
"""

from dataclasses import asdict

import pandas as pd
import streamlit as st
from spacy import displacy

from news_events.extraction import extract_events
from news_events.lexicon import load_lexicon
from news_events.nlp import load_nlp


@st.cache_resource
def get_nlp():
    return load_nlp()


st.set_page_config(page_title="Ekstrakcja wydarzeń", layout="wide")
st.title("Ekstrakcja wydarzeń z newsów")

text = st.text_area("Tekst artykułu", height=200)

if st.button("Analizuj", disabled=not text.strip()):
    doc = get_nlp()(text)
    records = extract_events(doc, load_lexicon())

    if records:
        st.dataframe(pd.DataFrame([asdict(r) for r in records]), hide_index=True)
    else:
        st.info("Nie znaleziono triggerów z leksykonu.")

    with st.expander("Drzewa zależności"):
        for sent in doc.sents:
            html = displacy.render(sent, style="dep", options={"compact": True})
            st.html(html)
