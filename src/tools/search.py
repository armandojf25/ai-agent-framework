from .base import Tool

class WebSearchTool(Tool):
    name = "web_search"
    description = "Search the web for information. Input: {'query': 'search query'}"

    def execute(self, input: dict) -> str:
        # Placeholder — integrate with real search API
        return f"Search results for: {input.get('query', '')}"
