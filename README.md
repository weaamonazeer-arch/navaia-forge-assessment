# Arabic Content Team — NavaiaForge Assessment

## What it does
A 3-agent AI workforce that researches any topic and produces 
a professional Arabic article for Saudi business audiences.

## Agents
- **Researcher** — Finds and summarizes key information
- **Arabic Writer** — Writes a professional Arabic article
- **Reviewer** — Reviews quality and suggests improvements

## Setup
1. Install Docker and Python 3.10+
2. Get an OpenRouter API key from openrouter.ai
3. Clone this repo and create `.env` file
4. Run: `docker compose -f docker-compose.dist.yml up -d`
5. Run: `python setup.py`
6. Run: `python build_workforce.py`
7. Run: `python run_test.py`

## Files
- `setup.py` — Register and get API key
- `build_workforce.py` — Create the workforce and agents
- `run_test.py` — Run a task and see results
- `publish.py` — Sync and publish to marketplace
