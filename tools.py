from langchain.tools import tool
from tavily import TavilyClient
from bs4 import BeautifulSoup
import os
import requests
from rich import print
from dotenv import load_dotenv

load_dotenv()

tavily_client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

@tool
def web_search(query: str) -> str:
    """Search the web for recent and reliable information on a topic. Return titles, URLs and snippets."""

    result = tavily_client.search(query=query, max_results=5)

    out = []

    for r in result["results"]:   # <-- results, not result
        out.append(
            f"Title: {r['title']}\n"
            f"URL: {r['url']}\n"
            f"Snippet: {r['content'][:300]}\n"
        )

    return "\n----\n".join(out)

@tool
def scrape_url(url: str) -> str:
    """Scrape and return clean text content from a given URL for deeper reading."""
    try:
        resp = requests.get(url, timeout=8, headers={"User-Agent": "Mozilla/5.0"})
        soup = BeautifulSoup(resp.text, "html.parser")
        for tag in soup(["script", "style", "nav", "footer"]):
            tag.decompose()
        return soup.get_text(separator=" ", strip=True)[:3000]
    except Exception as e:
        return f"Could not scrape URL: {str(e)}"
    
print(scrape_url.invoke("https://timesofindia.indiatimes.com/sports/cricket/news/vaibhav-sooryavanshi-is-a-motivation-for-youngsters-all-over-the-world-niroshan-dickwella-ahead-of-sri-lanka-tri-series/articleshow/131601005.cms"))  

from rich import print
from dotenv import load_dotenv

load_dotenv()

tavily_client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

@tool
def web_search(query: str) -> str:
    """Search the web for recent and reliable information on a topic. Return titles, URLs and snippets."""

    result = tavily_client.search(query=query, max_results=5)

    out = []

    for r in result["results"]:   # <-- results, not result
        out.append(
            f"Title: {r['title']}\n"
            f"URL: {r['url']}\n"
            f"Snippet: {r['content'][:300]}\n"
        )

    return "\n----\n".join(out)

@tool
def scrape_url(url: str) -> str:
    """Scrape and return clean text content from a given URL for deeper reading."""
    try:
        resp = requests.get(url, timeout=8, headers={"User-Agent": "Mozilla/5.0"})
        soup = BeautifulSoup(resp.text, "html.parser")
        for tag in soup(["script", "style", "nav", "footer"]):
            tag.decompose()
        return soup.get_text(separator=" ", strip=True)[:3000]
    except Exception as e:
        return f"Could not scrape URL: {str(e)}"
    
print(scrape_url.invoke("https://timesofindia.indiatimes.com/sports/cricket/news/vaibhav-sooryavanshi-is-a-motivation-for-youngsters-all-over-the-world-niroshan-dickwella-ahead-of-sri-lanka-tri-series/articleshow/131601005.cms"))  