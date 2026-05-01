# Architecture Diagram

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

## Explanation

The project has two data-source modes:

1. **Local RDF/Turtle mode**: loads `data/research_kg.ttl` or an uploaded `.ttl` file using `rdflib`.
2. **Live Wikidata mode**: sends SPARQL directly to the Wikidata Query Service using `SPARQLWrapper`.

The local mode demonstrates natural-language question answering using a rule-based question classifier. The classifier maps questions to SPARQL templates, runs them over the local RDF graph, and produces a readable answer through the reasoning layer.

The Wikidata mode demonstrates live querying against a real public knowledge graph endpoint.
