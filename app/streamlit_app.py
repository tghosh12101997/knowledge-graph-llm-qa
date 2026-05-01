import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT))

import streamlit as st
import pandas as pd
from kgqa.pipeline import KnowledgeGraphQAPipeline


st.set_page_config(
    page_title="KG + LLM QA System",
    page_icon="🧠",
    layout="wide",
)

st.title("Knowledge Graph + LLM Question Answering System")
st.caption("Ask natural language questions over a local RDF/Turtle knowledge graph.")


@st.cache_resource
def load_pipeline(kg_path: str, cache_key: str):
    pipe = KnowledgeGraphQAPipeline(kg_path=kg_path)
    pipe.load()
    return pipe


with st.sidebar:
    st.header("Data Source")

    source_mode = st.radio(
        "Choose local KG source",
        ["Default sample KG", "Upload Turtle file"],
    )

    uploaded_file = None

    if source_mode == "Upload Turtle file":
        uploaded_file = st.file_uploader("Upload RDF/Turtle file", type=["ttl"])

        if uploaded_file is not None:
            uploaded_path = ROOT / "data" / "uploaded_kg.ttl"
            uploaded_path.write_bytes(uploaded_file.getvalue())
            kg_path = str(uploaded_path)
            active_domain = "cities"
        else:
            kg_path = str(ROOT / "data" / "research_kg.ttl")
            active_domain = "research"
            st.info("Upload a .ttl file or continue with the default sample KG.")
    else:
        kg_path = str(ROOT / "data" / "research_kg.ttl")
        active_domain = "research"

    st.write("Current source:")
    st.code(kg_path)

    st.header("Example Questions")

    research_examples = [
        "Which papers use knowledge graphs?",
        "Who authored the paper about GraphRAG?",
        "Which projects use SPARQL?",
    ]

    city_examples = [
        "Which cities are in the knowledge graph?",
        "Which cities have population data?",
        "What are the largest cities by population?",
    ]

    if active_domain == "cities":
        examples = city_examples
    else:
        examples = research_examples

    selected_example = st.selectbox(
        "Pick a question",
        examples,
        key=f"question_examples_{active_domain}",
    )


try:
    cache_key = f"{kg_path}_{active_domain}"
    pipeline = load_pipeline(kg_path, cache_key)
except Exception as exc:
    st.error("Could not load the knowledge graph.")
    st.exception(exc)
    st.stop()


question = st.text_input(
    "Ask a question",
    value=selected_example,
    key=f"question_input_{active_domain}",
)

if st.button("Ask", type="primary"):
    result = pipeline.ask(question)

    st.subheader("Answer")
    st.text(result["answer"])

    st.subheader("Generated SPARQL")
    st.code(result["sparql_query"], language="sparql")

    st.subheader("Raw Results")
    rows = result["rows"]

    if rows:
        st.dataframe(pd.DataFrame(rows), use_container_width=True)
    else:
        st.warning("No results found.")


st.divider()

st.markdown(
    """
    **Note:** The local demo uses a deterministic rule-based mapper from question to SPARQL.  
    For a stronger version, connect the `LLMReasoner` layer to Ollama/OpenAI and let it generate or refine SPARQL.
    """
)