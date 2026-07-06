# app/tools/tavily_search.py

import os
from dotenv import load_dotenv
from tavily import TavilyClient
import requests
load_dotenv()

client = TavilyClient(
    api_key=os.getenv("TAVILY_API_KEY")
)


def search_web(query: str, max_results: int = 5):
    """
    Search the web and return Tavily results.
    """

    try:
        response = client.search(
            query=query,
            max_results=max_results,
            search_depth="advanced"
        )

        

        return response.get("results", [])
    
    except requests.exceptions.ConnectionError:
        print(
            "Cannot connect to Tavily. "
            "Check internet or DNS."
        )
        return []


    except Exception as e:
        print(f"Tavily Error: {e}")
        return []





