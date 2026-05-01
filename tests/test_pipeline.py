from kgqa.pipeline import KnowledgeGraphQAPipeline


def test_pipeline_returns_results():
    pipeline = KnowledgeGraphQAPipeline("data/research_kg.ttl")
    pipeline.load()
    result = pipeline.ask("Which papers use knowledge graphs?")
    assert result["rows"]
    assert "SPARQL" in result["sparql_query"] or "SELECT" in result["sparql_query"]
