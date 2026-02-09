# AI Cybersecurity Expert System

This module implements the AI Cybersecurity Expert System as outlined in the blueprint.

## Structure
- `src/main.py`: Main entry point for the RAG system.
- `data/cve_2024`: Directory for CVE data files.
- `requirements.txt`: Python dependencies.

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Ensure Ollama is running with the `llama3.1:70b` model pulled:
   ```bash
   ollama pull llama3.1:70b
   ollama serve
   ```

3. Populate `data/cve_2024` with relevant documents (PDF, TXT, MD, etc.).

4. Run the script:
   ```bash
   python src/main.py
   ```

## Note
This is a starter implementation based on the blueprint. Full functionality requires a running Ollama instance and populated data.
