from typing import Any
from SPARQLWrapper import SPARQLWrapper, JSON


class WikidataStore:
    """Queries the live Wikidata SPARQL endpoint."""

    def __init__(self, endpoint_url: str = "https://query.wikidata.org/sparql"):
        self.endpoint_url = endpoint_url
        self.sparql = SPARQLWrapper(endpoint_url)
        self.sparql.addCustomHttpHeader(
            "User-Agent",
            "KG-LLM-QA-Portfolio/1.0 (educational portfolio project)"
        )

    def query(self, sparql_query: str) -> list[dict[str, Any]]:
        self.sparql.setQuery(sparql_query)
        self.sparql.setReturnFormat(JSON)
        results = self.sparql.query().convert()

        rows: list[dict[str, Any]] = []
        for result in results.get("results", {}).get("bindings", []):
            row: dict[str, Any] = {}
            for key, value in result.items():
                row[key] = value.get("value")
            rows.append(row)
        return rows
