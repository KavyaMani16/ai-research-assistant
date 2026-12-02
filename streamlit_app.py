import streamlit as st
from main import run_research
st.set_page_config(
    page_title = "AI Research Assistant",
    page_icon = "🔎"
)
st.title("AI Research Assistant")
st.write(
    "Search a topic, summarize research findings, "
    "and generate a structured report."
)
topic = st.text_input(
    "Research Topic",
    placeholder="Applications Of Generative AI"
)
if st.button("Generate Research Report"):
    if not topic.strip():
        st.warning("Please enter a research topic.")
    else:
        try:
            with st.spinner("Researching and writing your report..."):
                report = run_research(topic)
            st.markdown(report)
        except Exception as e:
            st.error(f"An error occured: {e}")