import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT))

import streamlit as st
import pandas as pd
from kgqa.wikidata_store import WikidataStore


st.set_page_config(
    page_title="Wikidata SPARQL QA Demo",
    page_icon="🌍",
    layout="wide",
)

st.title("Live Wikidata SPARQL QA Demo")
st.caption("Query the Wikidata Knowledge Graph directly through its public SPARQL endpoint.")

store = WikidataStore()

default_query = """
SELECT ?city ?cityLabel ?population WHERE {
  ?city wdt:P31 wd:Q515;
        wdt:P1082 ?population.

  SERVICE wikibase:label {
    bd:serviceParam wikibase:language "en".
  }
}
ORDER BY DESC(?population)
LIMIT 20
""".strip()

with st.sidebar:
    st.header("Data Source")
    st.write("Live endpoint:")
    st.code("https://query.wikidata.org/sparql")
    st.header("What this app does")
    st.write("This does not load a local .ttl file. It sends SPARQL queries to Wikidata and displays the returned table.")

st.subheader("SPARQL Query")
query_text = st.text_area(
    "Edit your Wikidata SPARQL query",
    value=default_query,
    height=320,
)

if st.button("Run Query", type="primary"):
    try:
        rows = store.query(query_text)
        st.subheader("Results")
        if rows:
            st.dataframe(pd.DataFrame(rows), use_container_width=True)
        else:
            st.warning("No results found.")

        st.subheader("Query Used")
        st.code(query_text, language="sparql")
    except Exception as exc:
        st.error("Query failed. Check your SPARQL syntax or try a smaller LIMIT.")
        st.exception(exc)
