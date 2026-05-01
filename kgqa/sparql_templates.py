PREFIXES = """
PREFIX ex: <http://example.org/kg/>
PREFIX schema: <https://schema.org/>

PREFIX wd: <http://www.wikidata.org/entity/>
PREFIX wdt: <http://www.wikidata.org/prop/direct/>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>
"""


SPARQL_TEMPLATES = {
    # -----------------------------
    # Research paper KG templates
    # -----------------------------
    "papers_about_kg": """
SELECT ?paper ?title WHERE {
  ?paper a schema:ScholarlyArticle ;
         schema:name ?title ;
         schema:about ex:Knowledge_Graph .
}
""",

    "authors_of_graphrag": """
SELECT ?author ?name WHERE {
  ?paper schema:name ?title ;
         schema:author ?author .
  ?author schema:name ?name .
  FILTER(CONTAINS(LCASE(STR(?title)), "graphrag"))
}
""",

    "projects_using_sparql": """
SELECT ?project ?name WHERE {
  ?project schema:name ?name ;
           schema:softwareRequirements ?tool .
  FILTER(CONTAINS(LCASE(STR(?tool)), "sparql"))
}
""",

    # -----------------------------
    # Wikidata city TTL templates
    # -----------------------------
    "list_cities": """
SELECT ?city ?cityLabel WHERE {
  ?city wdt:P31 wd:Q515 ;
        rdfs:label ?cityLabel .
}
LIMIT 100
""",

    "cities_with_population": """
SELECT ?city ?cityLabel ?population WHERE {
  ?city wdt:P31 wd:Q515 ;
        rdfs:label ?cityLabel ;
        wdt:P1082 ?population .
}
LIMIT 100
""",

    "largest_cities": """
SELECT ?city ?cityLabel ?population WHERE {
  ?city wdt:P31 wd:Q515 ;
        rdfs:label ?cityLabel ;
        wdt:P1082 ?population .
}
ORDER BY DESC(xsd:integer(?population))
LIMIT 20
""",

    "unknown": """
SELECT ?s ?p ?o WHERE {
  ?s ?p ?o .
}
LIMIT 20
""",
}


def get_sparql_template(intent: str) -> str:
    query_body = SPARQL_TEMPLATES.get(intent, SPARQL_TEMPLATES["unknown"])
    return PREFIXES + query_body