# Mexican Caribbean Hotel Market Agent

A Python and LangChain project that implements a ReAct agent for hotel market analysis in Quintana Roo, Mexico.

The project explores how a domain-specific conversational interface can support questions about hotel-market indicators without presenting itself as a replacement for official data or professional advice.

## Requirements

- Python 3.10 o superior
- Git
- An OpenAI API key

## Quick start

### 1. Create and activate a virtual environment

Windows PowerShell:

```powershell
py -3.10 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

macOS o Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 3. Configure environment variables

Copy `.env.example` to `.env` and add your key:

```dotenv
OPENAI_API_KEY=sk-proj-tu_clave_real
OPENAI_MODEL=gpt-4o-mini
OPENAI_TEMPERATURE=0
LANGCHAIN_VERBOSE=false
```

### 4. Run the agent

```bash
python main.py
```

Custom query:

```bash
python main.py "Analiza ocupación, ADR y RevPAR de Cancún para 2026"
```

## Example question

```text
Analyze occupancy, ADR, and RevPAR for Cancun in 2026.
```

## Project notes

```bash
git init -b main
git add .
git commit -m "feat: create Mexican Caribbean hotel market agent"
```

The included tools use simulated data. This project must not be used as an official source for investment or revenue-management decisions.
