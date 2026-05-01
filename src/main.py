from kgqa.pipeline import KnowledgeGraphQAPipeline


def main():
    pipeline = KnowledgeGraphQAPipeline("data/research_kg.ttl")
    pipeline.load()

    question = "Which papers use knowledge graphs?"
    result = pipeline.ask(question)

    print("Question:", result["question"])
    print("\nAnswer:")
    print(result["answer"])
    print("\nSPARQL:")
    print(result["sparql_query"])


if __name__ == "__main__":
    main()
