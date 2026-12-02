import gradio as gr
from main import run_research
def generate_report(topic):
    if not topic.strip():
        return "Please enter a research topic."

    try:
        report = run_research(topic)
        return report
    except Exception as e:
        return f"An error occured: {e}"

with gr.Blocks(title="AI Research Assistant") as demo:
    gr.Markdown("# AI Research Assistant")
    gr.Markdown("Enter a topic to research, summarize, and generate a report.")

    topic_input = gr.Textbox(
        label="Research Topic",
        placeholder="e.g., Applications Of Generative AI in Education"
    )
    generate_button = gr.Button("Generate Research Report")
    report_output = gr.Markdown(label="Research Report")
    generate_button.click(
        fn=generate_report,
        inputs=topic_input,
        outputs=report_output
    )

demo.launch()