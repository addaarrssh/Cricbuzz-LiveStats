# Cricbuzz LiveStats

This is a Streamlit-based cricket analytics project built with local cricket datasets and Cricbuzz API support.

## Features

- Home page with project overview
- Live Match Center with API fallback
- IPL dashboard with direct scorecard lookup and API-based filtering
- Player analytics with batting and bowling leaderboards
- SQL analytics page with 25 ready-made queries
- CRUD page for player data management
- SQLite database generated automatically from CSV files

## Run the project

```bash
cd "/Users/adarshsahu/Documents/Cricbuzz LiveStats"
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run main.py
```

## Optional live API setup

If you have RapidAPI Cricbuzz credentials:

```bash
export CRICBUZZ_API_KEY="your_key_here"
export CRICBUZZ_API_HOST="cricbuzz-cricket.p.rapidapi.com"
streamlit run main.py
```

## Database tables

- `players`
- `matches`
- `batting_summary`
- `bowling_summary`

## Project idea

This project uses the local T20 World Cup dataset already available on the machine, so the dashboard works even without API access.
