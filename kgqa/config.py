import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Settings:
    kg_source_type: str = os.getenv("KG_SOURCE_TYPE", "local")
    local_kg_path: str = os.getenv("LOCAL_KG_PATH", "data/research_kg.ttl")
    wikidata_endpoint: str = os.getenv("WIKIDATA_ENDPOINT", "https://query.wikidata.org/sparql")
    llm_provider: str = os.getenv("LLM_PROVIDER", "none")
    ollama_base_url: str = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
    ollama_model: str = os.getenv("OLLAMA_MODEL", "llama3.1")


def get_settings() -> Settings:
    return Settings()
