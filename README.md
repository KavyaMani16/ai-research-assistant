
# AI Research Assistant

An AI-powered research assistant that searches the web for relevant information, summarizes research findings, and generates structured research reports using generative AI.

## Live Demo

Try the deployed application:

[Launch AI Research Assistant](https://ai-research-assistant-nc4xa7lubx8qgjqcjlguhg.streamlit.app/)

## Features

- **Web Research:** Searches for relevant information using DuckDuckGo.
- **Source Retrieval:** Fetches webpage content and reports whether a page could be retrieved successfully.
- **AI Summarization:** Summarizes research findings using the Google Gemini API.
- **Report Generation:** Creates structured reports containing key findings, opportunities, risks, limitations, conclusions, and sources.
- **Interactive Interface:** Provides a web interface built with Streamlit.

## Workflow

1. Enter a research topic.
2. The research agent searches for relevant sources.
3. The summarization agent summarizes the collected information.
4. The report-writing agent generates the final research report.
5. View the report in the Streamlit interface.

## Technologies Used

- Python
- Google Gemini API
- Streamlit
- DuckDuckGo Search (`ddgs`)
- Requests
- Beautiful Soup
- Python-dotenv

## Project Structure

```text
ai-research-assistant/
├── researcher.py
├── summarizer.py
├── report_writer.py
├── main.py
├── app.py
├── streamlit_app.py
├── requirements.txt
├── .gitignore
└── README.md
```

Note: The `.env` file stores the API key locally and must not be uploaded to GitHub. Configure the API key securely using Streamlit Community Cloud secrets for the deployed application.

## Setup and Installation

### 1. Clone the repository

```bash
git clone https://github.com/KavyaMani16/ai-research-assistant.git
cd ai-research-assistant
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the API key

Create a `.env` file in the project root:

```text
GEMINI_API_KEY=your_gemini_api_key
```

Replace the placeholder with your own Gemini API key. Never publish the key.

### 5. Run the application

To run the Streamlit interface:

```bash
streamlit run streamlit_app.py
```

To run the original Gradio interface:

```bash
python app.py
```

To run the command-line version:

```bash
python main.py
```

## Limitations

- Search results and webpage accessibility depend on external websites and search services.
- Some websites may block automated access.
- AI-generated summaries and reports may contain errors and should be checked against original sources.
- Successful webpage retrieval does not guarantee that information is accurate.

## Future Improvements

- More robust source credibility assessment.
- Improved citation verification.
- Downloadable PDF reports.
- Research history and report export.
- Additional AI models and research sources.

## Author

Kavya Mani
