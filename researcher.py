from ddgs import DDGS
from ddgs.exceptions import DDGSException
import requests
from bs4 import BeautifulSoup
def verify_source(url):
    try:
        response = requests.get(
            url,
            timeout=10,
            headers={"User-Agent": "Mozilla/5.0"}
        )
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")
        for element in soup(["script", "style", "nav", "footer", "header"]):
            element.decompose()
        page_text = soup.get_text(separator=" ",strip=True)

        if not page_text:
            return{
                "verified": False,
                "page_text": "",
                "status": "No readable text found"
            }
        return{
            "verified": True,
            "page_text": page_text[:10000],
            "status": "Page fetched successfully"
        }
    except requests.RequestException as e:
        return {
            "verified": False,
            "page_text": "",
            "status": f"Could not fetch page: {e}"
        }
def research_topic(topic):
    try:
        search_query = topic
        search_results = DDGS().text(
        search_query,
        max_results=8,
        )
    except DDGSException as e:
        print(f"Search failed: {e}")
        return []

    research_data = []
    for result in search_results:
        url = result.get("href", "")
        source_check = verify_source(url)
        research_item = {
                "research_topic": topic,
                "title": result.get("title", ""),
                "url": url,
                "snippet": result.get("body", ""),
                "page_text": source_check["page_text"],
                "verification_status": source_check["status"]
            }
        research_data.append(research_item)
    return research_data
if __name__=="__main__":
    topic = input("Enter your research topic: ")
    results = research_topic(topic)
    for result in results:
        print("\nTitle:",result["title"])
        print("URL:",result["url"])
        print("Summary:",result["snippet"])
        print("Source status:", result["verification_status"])