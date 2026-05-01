from pathlib import Path
from typing import Any
from rdflib import Graph


class LocalRDFStore:
    """Loads and queries a local RDF/Turtle knowledge graph."""

    def __init__(self, kg_path: str):
        self.kg_path = Path(kg_path)
        self.graph = Graph()

    def load(self) -> None:
        if not self.kg_path.exists():
            raise FileNotFoundError(f"Knowledge graph file not found: {self.kg_path}")
        self.graph.parse(str(self.kg_path), format="turtle")

    def query(self, sparql_query: str) -> list[dict[str, Any]]:
        results = self.graph.query(sparql_query)
        rows: list[dict[str, Any]] = []
        for row in results:
            item: dict[str, Any] = {}
            for key, value in row.asdict().items():
                item[str(key)] = str(value)
            rows.append(item)
        return rows
