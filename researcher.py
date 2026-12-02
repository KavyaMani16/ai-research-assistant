from ddgs import DDGS
from ddgs.exceptions import DDGSException
def research_topic(topic):
    try:
        search_query = f"{topic} applications use cases across industries"
        search_results = DDGS().text(
        search_query,
        max_results=8,
        )
    except DDGSException as e:
        print(f"Search failed: {e}")
        return []

    research_data = []
    for result in search_results:
        research_item = {
                "research_topic": topic,
                "title": result.get("title", ""),
                "url": result.get("href", ""),
                "snippet": result.get("body", "")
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