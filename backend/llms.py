# backend/llms.py (Modified to remove the explicit 'ollama/' prefix)
from langchain_ollama import OllamaLLM
import litellm
import os

# Ensure Ollama API base is set for both litellm and langchain_ollama
litellm.ollama_api_base = "http://localhost:11434"
os.environ["OLLAMA_API_BASE"] = "http://localhost:11434"

def get_summarization_llm():
    """Initialize and return the LLM for summarization tasks."""
    # REVERT FIX: Use only the model name since it's installed locally.
    return OllamaLLM(model="qwen2.5-coder:0.5b") 

def get_insight_llm():
    """Initialize and return the LLM for insight extraction and literature search."""
    # REVERT FIX: Use only the model name since it's installed locally.
    return OllamaLLM(model="llama3:8b")