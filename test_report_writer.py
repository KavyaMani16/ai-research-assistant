from report_writer import write_report

sample_summary = """
Main Findings:
AI tools can help students organize research and summarize information.

Opportunities:
They can save time and improve access to information.

Risks and Limitations:
AI may produce inaccurate information, so sources should be verified.
"""

sample_research_data = [
    {
        "title": "AI in Education",
        "url": "https://example.com/ai-education",
        "snippet": "AI tools are increasingly used to support learning."
    },
    {
        "title": "Responsible AI",
        "url": "https://example.com/responsible-ai",
        "snippet": "AI-generated information should be checked for accuracy."
    }
]

report = write_report(sample_summary, sample_research_data)

print(report)