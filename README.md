# Resume Screener 📝

An AI-powered application built with Streamlit and Ollama that helps job seekers analyze their resumes against specific job roles. The app provides detailed feedback on content clarity, skill alignment, experience relevance, and more.

## Features

- **PDF Support**: Extract text directly from uploaded PDF resumes.
- **Custom Analysis**: Optionally enter a target job role for tailored feedback.
- **AI-Driven Insights**: Uses the `llama3.2` model via Ollama for intelligent review.
- **Key Assessment Areas**:
  - Content clarity and impact
  - Technical skills alignment
  - Experience relevance
  - Certifications and licenses
  - Projects and achievements
  - Specific improvement suggestions

## Prerequisites

- **Python 3.13+**
- **Ollama**: [Download and install Ollama](https://ollama.com/)
- **Llama 3.2 Model**: Run the following command to download the model:
  ```bash
  ollama pull llama3.2
  ```

## Installation

This project uses `uv` for dependency management. To set up the environment:

1. Clone the repository or navigate to the project directory.
2. Install dependencies using `uv`:
   ```bash
   uv sync
   ```

Alternatively, if you're using `pip`:
```bash
pip install streamlit PyPDF2 ollama
```

## Usage

Start the Streamlit app:
```bash
streamlit run main.py
```

1. Upload your resume (PDF format).
2. (Optional) Enter the job role you are applying for.
3. Click **Analyze Resume** to receive feedback.

## Tech Stack

- [Streamlit](https://streamlit.io/) - UI Framework
- [Ollama](https://ollama.ai/) - AI Model Integration
- [PyPDF2](https://pypdf2.readthedocs.io/) - PDF Text Extraction