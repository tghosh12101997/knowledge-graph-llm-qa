import argparse
from rdflib import Graph


def validate(path: str) -> None:
    graph = Graph()
    graph.parse(path, format="turtle")
    print(f"Valid RDF/Turtle file: {path}")
    print(f"Triple count: {len(graph)}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Validate a Turtle RDF knowledge graph.")
    parser.add_argument("path", nargs="?", default="data/research_kg.ttl")
    args = parser.parse_args()
    validate(args.path)
