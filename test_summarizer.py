from summarizer import summarize_research
sample_data = [
    {
       "title": "AI in Education",
        "url": "https://example.com/ai-education",
        "snippet": "AI tools can help students learn at their own pace and provide personalized feedback."  
    },
    {
        "title": "Challenges of AI",
        "url": "https://example.com/ai-challenges",
        "snippet": "AI systems can sometimes produce incorrect information, so their outputs need verification."
    },
]
summary = summarize_research(sample_data)
print("\nRESEARCH SUMMARY\n")
print(summary)