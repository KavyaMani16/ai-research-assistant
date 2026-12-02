
# AI Research Assistant

An AI-powered research assistant that searches the web for relevant information, summarizes research findings, and generates structured research reports using generative AI.

## Features

- **Web Research:** Searches for relevant information using DuckDuckGo.
- **Source Retrieval:** Fetches webpage content and reports whether a page could be retrieved successfully.
- **AI Summarization:** Summarizes research findings using the Gemini API.
- **Report Generation:** Creates a structured report with key findings, opportunities, risks, limitations, conclusion, and sources.
- **Interactive Interface:** Provides a simple web interface built with Gradio.

## Workflow

1. Enter a research topic.
2. The research agent searches for relevant sources.
3. The summarization agent summarizes the collected information.
4. The report-writing agent generates the final research report.
5. View the report in the Gradio interface.

## Technologies Used

- Python
- Google Gemini API
- Gradio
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
├── test_summarizer.py
├── test_report_writer.py
├── .env
├── .gitignore
└── README.md
```

Note: The `.env` file stores the API key locally and must not be uploaded to GitHub.

## Setup and Installation

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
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
pip install ddgs requests beautifulsoup4 python-dotenv google-genai gradio
```

### 4. Configure the API key

Create a `.env` file in the project root:

```text
GEMINI_API_KEY=your_gemini_api_key
```

Replace the placeholder with your own Gemini API key. Never publish the key.

### 5. Run the application

```bash
python app.py
```

Open the local URL displayed in the terminal to use the application.

To run the command-line version instead:

```bash
python main.py
```

## Limitations

- Search results and webpage accessibility depend on external websites and search services.
- Some websites may block automated access.
- AI-generated summaries and reports may contain errors and should be checked against the original sources.
- Successful webpage retrieval does not guarantee that the information is accurate.

## Future Improvements

- More robust source credibility assessment.
- Improved citation verification.
- Downloadable PDF reports.
- Research history and report export.
- Additional AI models and research sources.

## Author

Kavya Mani
