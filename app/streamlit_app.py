"""GUI: wklejony artykuł -> tabela rekordów wydarzeń i drzewa zależności (displaCy).

Uruchomienie: uv run streamlit run app/streamlit_app.py
"""

import streamlit as st

st.set_page_config(page_title="Ekstrakcja wydarzeń", layout="wide")
st.title("Ekstrakcja wydarzeń z newsów")

text = st.text_area("Tekst artykułu", height=200)
st.button("Analizuj", disabled=True, help="Ekstrakcja nie jest jeszcze podłączona")
