# CrewAI Metadata Generator

A modularized Python project that extracts metadata from files using CrewAI LLM agents.

## Overview

This project demonstrates a modularized approach to building a metadata extraction tool that leverages the CrewAI agent framework and an LLM. It reads input files (CSV, Excel, JSON, SQL/TXT), creates a Task for an agent to extract schema and metadata, and returns a JSON metadata structure.

## Project tree

```
CrewAI-metadata-generator/
├─ .gitignore
├─ README.md
├─ requirements.txt
├─ .env.example
├─ src/
│  └─ crewai_metadata/
│     ├─ __init__.py
│     ├─ config.py
│     ├─ llm_client.py
│     ├─ file_loader.py
│     ├─ agent_manager.py
│     └─ cli.py
├─ tests/
│  └─ test_file_loader.py
```

## Prerequisites

- Python 3.9+
- Access to the configured LLM endpoint (default: http://localhost:11434/v1)
- `crewai` Python package installed and working credentials if required.

## Setup

1. Create and activate a virtual environment:

```bash
python -m venv venv
source venv/bin/activate  # macOS/Linux
# or
venv\Scripts\activate  # Windows
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Create a `.env` file from template and fill values:

```bash
cp .env.example .env
```

## Usage

Run CLI:

```bash
python -m src.crewai_metadata.cli /path/to/file.csv --sample-rows 10
```

## Push to GitHub (example)

```bash
git init
git add .
git commit -m "Initial modularized CrewAI metadata generator"
git branch -M main
git remote add origin git@github.com:<your_user>/CrewAI-metadata-generator.git
git push -u origin main
```

## Notes

- For large CSV/Excel files, use chunking (`pd.read_csv(..., chunksize=...)`) instead of loading entire file.
- Sanitize and limit input sent to the LLM.
- Add retries and timeouts around LLM calls for resilience.
