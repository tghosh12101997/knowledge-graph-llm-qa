from kgqa.local_store import LocalRDFStore
from kgqa.question_classifier import QuestionClassifier
from kgqa.sparql_templates import get_sparql_template


class KnowledgeGraphQAPipeline:
    """
    Main QA pipeline.

    Flow:
    Question -> Intent -> SPARQL template -> RDF query -> Answer
    """

    def __init__(self, kg_path: str):
        self.kg_path = kg_path
        self.store = LocalRDFStore(kg_path=kg_path)
        self.classifier = QuestionClassifier()

    def load(self):
        self.store.load()

    def ask(self, question: str) -> dict:
        intent = self.classifier.classify(question)

        sparql_query = get_sparql_template(intent)

        rows = self.store.query(sparql_query)

        answer = self._generate_answer(intent, rows)

        return {
            "question": question,
            "intent": intent,
            "sparql_query": sparql_query,
            "rows": rows,
            "answer": answer,
        }

    def _generate_answer(self, intent: str, rows: list[dict]) -> str:
        if not rows:
            return "I could not find matching facts in the knowledge graph."

        if intent == "papers_about_kg":
            titles = [row.get("title", "") for row in rows]
            return "The papers about knowledge graphs are: " + ", ".join(titles)

        if intent == "authors_of_graphrag":
            names = [row.get("name", "") for row in rows]
            return "The authors are: " + ", ".join(names)

        if intent == "projects_using_sparql":
            names = [row.get("name", "") for row in rows]
            return "The projects using SPARQL are: " + ", ".join(names)

        if intent == "list_cities":
            cities = [row.get("cityLabel", "") for row in rows]
            return "The cities in the knowledge graph are: " + ", ".join(cities)

        if intent == "cities_with_population":
            city_text = [
                f"{row.get('cityLabel', '')}: {row.get('population', '')}"
                for row in rows
            ]
            return "Cities with population data: " + ", ".join(city_text)

        if intent == "largest_cities":
            city_text = [
                f"{row.get('cityLabel', '')}: {row.get('population', '')}"
                for row in rows
            ]
            return "Largest cities by population: " + ", ".join(city_text)

        return "I found matching facts in the knowledge graph."