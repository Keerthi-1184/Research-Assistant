# 🧠 Medical Research Assistant

The Medical Research Assistant is a Streamlit application designed to streamline the literature review process for medical topics. It automates searching for recent papers on **PubMed**, summarizing their abstracts using a local Large Language Model (LLM) powered by **Ollama**, and extracting key insights, all presented in an interactive, user-friendly interface.

## ✨ Features

* **PubMed Data Retrieval:** Uses the NCBI E-utilities API to search for recent medical papers based on a given query.
* **Robust Data Parsing:** Employs custom XML parsing in `tools.py` to reliably extract titles, authors, abstracts, journals, and publication years, handling common variations in PubMed XML structure.
* **Local LLM Summarization:** Uses the lightweight **`qwen2.5-coder:0.5b`** model (via Ollama) to generate concise 2-3 sentence summaries of paper abstracts.
* **Insight Extraction:** Uses the powerful **`llama3:8b`** model (via Ollama) to analyze the summaries and extract key insights and implications.
* **Interactive Frontend:** Displays results in a clean Streamlit interface with **collapsible sections** for abstracts, summaries, and insights, along with a direct **PubMed link** for each paper.

***

## 🛠️ Prerequisites

Before running the application, you must have the following installed and configured:

1.  **Python:** Python 3.9+ is recommended.
2.  **Ollama:** The Ollama server must be **installed and actively running** locally on your machine. The application expects it to be accessible at `http://localhost:11434`.

### **Ollama Model Setup**

You **must** download the two specific models used by the application into your local Ollama instance. If these models are not present, you will receive a 404 error when the app tries to connect.

Open your terminal and run the following commands:

```bash
# 1. Summarization LLM
ollama pull qwen2.5-coder:0.5b

# 2. Insight Extraction LLM
ollama pull llama3:8b

🚀 Installation and Setup
Project Structure: Ensure your files are organized within a project structure similar to this:

medical_research_chatbot/
├── frontend/
│   └── app.py
└── backend/
    ├── agents.py
    ├── llms.py
    ├── tasks.py
    ├── tools.py
    └── utils.py
Install Python Dependencies: The project relies on libraries for the LLM interface (langchain-ollama), orchestration (crewai), API handling (requests, litellm), and the user interface (streamlit).

Bash

pip install streamlit crewai langchain-ollama litellm requests
🏃 How to Run
Start Ollama: Ensure the Ollama server is running in the background.

Run the Streamlit App: Navigate to the project root directory and run the following command to start the frontend application:

Bash

streamlit run frontend/app.py
Usage: The application will open in your web browser. Enter a medical research topic (e.g., "Diabetes and AI") and click "Start Research".