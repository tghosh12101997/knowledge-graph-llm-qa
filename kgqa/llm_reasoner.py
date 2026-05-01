class LLMReasoner:
    """
    Lightweight reasoning layer.

    The portfolio demo keeps this offline-safe. It explains SPARQL results in
    natural language without requiring an API key. You can later connect Ollama,
    OpenAI, or another LLM provider here.
    """

    def summarize(self, question: str, rows: list[dict]) -> str:
        if not rows:
            return "I could not find matching facts in the knowledge graph."

        count = len(rows)
        lines = [f"I found {count} matching result(s) for your question."]

        for i, row in enumerate(rows[:5], start=1):
            readable = ", ".join(f"{k}: {v}" for k, v in row.items())
            lines.append(f"{i}. {readable}")

        if count > 5:
            lines.append(f"...and {count - 5} more result(s).")

        return "\n".join(lines)
