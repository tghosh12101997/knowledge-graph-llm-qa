# Knowledge Graph + LLM Question Answering System

A portfolio-ready project where users can ask natural language questions and receive answers from a knowledge graph using SPARQL and a lightweight reasoning layer.

The project supports two data-source modes:

1. **Local RDF/Turtle knowledge graph** using `rdflib`
2. **Live Wikidata SPARQL endpoint** using `SPARQLWrapper`

---

## Project Features

- Natural language question input
- SPARQL query generation through a rule-based mapper
- Local RDF/Turtle knowledge graph support
- Upload your own `.ttl` file from the Streamlit sidebar
- Live Wikidata SPARQL demo
- Readable answer generation layer
- Raw SPARQL result table
- Architecture diagram
- Demo guide
- Future work section
- Basic tests

---

## Project Structure

```text
kg_llm_qa_system_updated/
├── app/
│   ├── streamlit_app.py       # Local KG QA app
│   └── wikidata_app.py        # Live Wikidata SPARQL app
├── assets/
│   └── sample_questions.md
├── data/
│   └── research_kg.ttl        # Default local knowledge graph
├── docs/
│   ├── architecture.md
│   └── architecture.mmd
├── kgqa/
│   ├── config.py
│   ├── local_store.py
│   ├── wikidata_store.py
│   ├── sparql_templates.py
│   ├── question_classifier.py
│   ├── llm_reasoner.py
│   └── pipeline.py
├── scripts/
│   └── validate_kg.py
├── src/
│   └── main.py
├── tests/
│   └── test_pipeline.py
├── DEMO.md
├── FUTURE_WORK.md
├── README.md
├── requirements.txt
└── .env.example
```

---

## Setup

### 1. Extract the zip file

```bash
unzip kg_llm_qa_system_updated.zip
cd kg_llm_qa_system_updated
```

On Windows, you can also right-click the zip and choose **Extract All**, then open the extracted folder in VS Code or Cursor.

### 2. Create a virtual environment

#### Windows PowerShell

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, run:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
.venv\Scripts\Activate.ps1
```

#### Git Bash / Linux / macOS

```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## Run the Local Knowledge Graph QA App

```bash
streamlit run app/streamlit_app.py
```

Then open the Streamlit URL, usually:

```text
http://localhost:8501
```

Example questions:

```text
Which papers use knowledge graphs?
Who authored the paper about GraphRAG?
Which projects use SPARQL?
Show all technologies used in the knowledge graph.
Which projects are related to ontology?
```

---

## Run the Live Wikidata App

```bash
streamlit run app/wikidata_app.py
```

This app queries the live Wikidata endpoint:

```text
https://query.wikidata.org/sparql
```

The default query fetches cities and their populations.

---

## Run the CLI Demo

```bash
python src/main.py
```

---

## Validate the Local Knowledge Graph

```bash
python scripts/validate_kg.py
```

To validate another Turtle file:

```bash
python scripts/validate_kg.py data/your_file.ttl
```

---

## Run Tests

```bash
pytest
```

---

## How to Change the Data Source

### Option 1: Replace the default local data file

Replace:

```text
data/research_kg.ttl
```

with your own Turtle file.

Then run:

```bash
streamlit run app/streamlit_app.py
```

### Option 2: Upload a Turtle file in the app

1. Run the local app.
2. In the sidebar, choose **Upload Turtle file**.
3. Upload your `.ttl` file.

Important: the default question classifier is written for the included research ontology. If your ontology has different classes or predicates, update:

```text
kgqa/question_classifier.py
kgqa/sparql_templates.py
```

### Option 3: Use Wikidata as the data source

Run:

```bash
streamlit run app/wikidata_app.py
```

Then edit the SPARQL query directly in the app.

---

## Architecture

```mermaid
flowchart LR
    U[User] --> UI[Streamlit UI]

    UI --> Choice{Data source}

    Choice --> Local[Local RDF/Turtle KG]
    Choice --> WD[Live Wikidata Endpoint]

    Local --> RDFStore[rdflib Graph Store]
    WD --> SPARQLWrapper[SPARQLWrapper Client]

    UI --> NLQ[Natural Language Question]
    NLQ --> Classifier[Question Classifier / NL to SPARQL Mapper]
    Classifier --> Query[SPARQL Query]

    Query --> RDFStore
    Query --> SPARQLWrapper

    RDFStore --> Results[Structured Results]
    SPARQLWrapper --> Results

    Results --> Reasoner[LLM Reasoning Layer]
    Reasoner --> Answer[Readable Answer + Table + SPARQL]
    Answer --> UI
```

A separate architecture file is available here:

```text
docs/architecture.md
```

---

## What to Mention in Your Portfolio

This project demonstrates:

- RDF knowledge graph modeling
- SPARQL querying
- Natural language to structured query mapping
- Streamlit-based interactive demo
- Local KG and remote KG data-source handling
- Foundation for GraphRAG and LLM-based semantic QA

---

## Future Work

See:

```text
FUTURE_WORK.md
```
