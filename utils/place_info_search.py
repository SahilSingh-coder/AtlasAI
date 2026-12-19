
from langchain_tavily import TavilySearch


class TavilyPlaceSearchTool:
    def __init__(self):
        self.tavily_tool = TavilySearch(
            topic="general",
            include_answer="advanced"
        )

    def _search(self, query: str) -> str:
        result = self.tavily_tool.invoke({"query": query})

        if isinstance(result, dict):
            return str(result.get("answer") or result)

        return str(result)

    def tavily_search_attractions(self, place: str) -> str:
        return self._search(
            f"Top tourist attractions and sightseeing places in {place}"
        )

    def tavily_search_restaurants(self, place: str) -> str:
        return self._search(
            f"Best restaurants and local food in {place}"
        )

    def tavily_search_activity(self, place: str) -> str:
        return self._search(
            f"Popular activities and experiences in {place}"
        )

    def tavily_search_transportation(self, place: str) -> str:
        return self._search(
            f"Available transportation options in {place}"
        )

