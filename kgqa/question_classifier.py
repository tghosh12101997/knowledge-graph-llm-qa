from kgqa import sparql_templates as templates


class QuestionClassifier:
    """
    Rule-based question classifier.

    Supports:
    1. Research paper demo KG
    2. Wikidata city TTL KG
    """

    def classify(self, question: str) -> str:
        q = question.lower().strip()

        # -----------------------------
        # Wikidata city questions
        # -----------------------------
        if "largest" in q and ("city" in q or "cities" in q or "population" in q):
            return "largest_cities"

        if "population" in q and ("city" in q or "cities" in q):
            return "cities_with_population"

        if (
            "which cities" in q
            or "list cities" in q
            or "cities are" in q
            or "cities in the knowledge graph" in q
        ):
            return "list_cities"

        # -----------------------------
        # Research paper questions
        # -----------------------------
        if "graphrag" in q and ("author" in q or "authored" in q or "who" in q):
            return "authors_of_graphrag"

        if "sparql" in q and ("project" in q or "projects" in q or "use" in q):
            return "projects_using_sparql"

        if "knowledge graph" in q or "knowledge graphs" in q:
            return "papers_about_kg"

        return "unknown"