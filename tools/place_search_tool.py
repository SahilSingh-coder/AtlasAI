
from typing import List
from langchain.tools import tool
from dotenv import load_dotenv
from utils.place_info_search import TavilyPlaceSearchTool


class PlaceSearchTool:
    def __init__(self):
        load_dotenv()
        self.tavily_search = TavilyPlaceSearchTool()
        self.place_search_tool_list = self._setup_tools()

    def _setup_tools(self) -> List:

        @tool
        def search_attractions(place: str) -> str:
            """Search tourist attractions in a destination."""
            return self.tavily_search.tavily_search_attractions(place)

        @tool
        def search_restaurants(place: str) -> str:
            """Search restaurants in a destination."""
            return self.tavily_search.tavily_search_restaurants(place)

        @tool
        def search_activities(place: str) -> str:
            """Search activities in a destination."""
            return self.tavily_search.tavily_search_activity(place)

        @tool
        def search_transportation(place: str) -> str:
            """Search transportation options in a destination."""
            return self.tavily_search.tavily_search_transportation(place)

        return [
            search_attractions,
            search_restaurants,
            search_activities,
            search_transportation
        ]
