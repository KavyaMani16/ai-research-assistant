import os
from dotenv import load_dotenv
from google import genai
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("GEMINI_API_KEY is missing from the .env file.")

client = genai.Client(api_key=api_key)
def write_report(summary,research_data):
    sources =""
    for item in research_data:
        sources += f"-{item['title']}: {item['url']}\n"
        prompt = f"""
You are an AI research report writer.

Create a professional research report using the information below.


Include these sections:
1. Title
2. Executive Summary
3. Key Findings
4. Opportunities
5. Risks and Limitations
6. Conclusion
7. Sources

Use the supplied summary as the basis of the report.
Do not invent facts.
Keep the report clear, organised, and professional.

Research Summary:
{summary}

Source Links:
{sources}
"""
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )
        return response.text
        

