# Demo Guide

## Demo 1: Local Knowledge Graph QA

Run:

```bash
streamlit run app/streamlit_app.py
```

Try these questions:

```text
Which papers use knowledge graphs?
Who authored the paper about GraphRAG?
Which projects use SPARQL?
Show all technologies used in the knowledge graph.
Which projects are related to ontology?
```

You will see:

- Natural language answer
- Generated SPARQL query
- Raw result table
- Active data source path

## Demo 2: Upload your own Turtle file

1. Start the local app.
2. In the sidebar, select `Upload Turtle file`.
3. Upload your `.ttl` file.
4. Ask questions.

Important: the current natural-language mapper is built around the sample research ontology. If your uploaded ontology uses different classes/properties, update:

```text
kgqa/question_classifier.py
kgqa/sparql_templates.py
```

## Demo 3: Live Wikidata SPARQL

Run:

```bash
streamlit run app/wikidata_app.py
```

Use the default query to fetch cities and their populations from Wikidata.

This app does not need a local `.ttl` file. It queries:

```text
https://query.wikidata.org/sparql
```
