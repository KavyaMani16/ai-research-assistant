import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY is missing from the .env file.")
client = genai.Client(api_key=api_key)
def summarize_research(research_data):
    research_text = ""


    for item in research_data:
        research_text += (
            f"Title: {item['title']}\n"
            f"Source: {item['url']}\n"
            f"Information: {item['snippet']}\n\n"
        )
    prompt = f"""
You are a careful AI research analyst.

Original research topic:
{research_data[0].get('research_topic', 'See the research results below')}

Your task is to summarize the supplied search results accurately.

Requirements:
1. Stay focused on the original research topic.
2. Identify the main findings and important facts.
3. Cover different relevant applications and industries when the topic is broad.
4. Do not let one narrow subtopic dominate unless the evidence justifies it.
5. Distinguish information explicitly stated in the supplied results
   from conclusions that are uncertain.
6. Do not invent statistics, dates, studies, or citations.
7. Identify risks and limitations only when supported by the supplied
   information.
8. If the snippets do not provide enough evidence, clearly say so.
9. Preserve source titles and URLs wherever relevant.

Research results:
{research_text}
"""
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
     )
    return response.text
