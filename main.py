from researcher import research_topic
from summarizer import summarize_research
from report_writer import write_report
def run_research(topic):
    print("\nStarting AI Research Assistant...")
    print("\nAgent 1: Researching the topic...")
    research_data = research_topic(topic)
    if not research_data:
        return "No research results were found. Please try another topic."
    print("\nAgent 2: Summarizing the research...")
    summary = summarize_research(research_data)
    print("\nAgent 3: Writing the final report...")
    report = write_report(summary,research_data)
    return report

if __name__=="__main__":
    topic = input("Enter a research topic: ")
    if topic.strip():
        final_report = run_research(topic)
        print("\n" + "=" * 60)
        print("FINAL RESEARCH REPORT")
        print("=" * 60)
        print(final_report)
    else:
        print("Please enter a valid research topic.")

    