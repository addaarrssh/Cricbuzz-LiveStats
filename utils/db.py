import sqlite3
from pathlib import Path

import pandas as pd


BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DATA_DIR = BASE_DIR / "data" / "raw"
DB_DIR = BASE_DIR / "data" / "db"
DB_PATH = DB_DIR / "cricbuzz_livestats.db"


RAW_FILES = {
    "players": RAW_DATA_DIR / "dim_players.csv",
    "matches": RAW_DATA_DIR / "dim_match_summary.csv",
    "batting": RAW_DATA_DIR / "fact_bating_summary.csv",
    "bowling": RAW_DATA_DIR / "fact_bowling_summary.csv",
}


def get_connection() -> sqlite3.Connection:
    DB_DIR.mkdir(parents=True, exist_ok=True)
    return sqlite3.connect(DB_PATH, check_same_thread=False)


def _read_and_clean_csvs() -> dict[str, pd.DataFrame]:
    players_df = pd.read_csv(RAW_FILES["players"]).fillna("")
    matches_df = pd.read_csv(RAW_FILES["matches"]).fillna("")
    batting_df = pd.read_csv(RAW_FILES["batting"]).fillna("")
    bowling_df = pd.read_csv(RAW_FILES["bowling"]).fillna("")

    matches_df["matchDate"] = pd.to_datetime(matches_df["matchDate"], errors="coerce")

    numeric_batting_cols = ["battingPos", "runs", "balls", "4s", "6s", "SR"]
    for col in numeric_batting_cols:
        batting_df[col] = pd.to_numeric(batting_df[col], errors="coerce").fillna(0)

    numeric_bowling_cols = [
        "overs",
        "maiden",
        "runs",
        "wickets",
        "economy",
        "0s",
        "4s",
        "6s",
        "wides",
        "noBalls",
    ]
    for col in numeric_bowling_cols:
        bowling_df[col] = pd.to_numeric(bowling_df[col], errors="coerce").fillna(0)

    return {
        "players": players_df,
        "matches": matches_df,
        "batting": batting_df,
        "bowling": bowling_df,
    }


def initialize_database() -> None:
    conn = get_connection()
    tables = pd.read_sql_query(
        "SELECT name FROM sqlite_master WHERE type='table';",
        conn,
    )
    expected_tables = {"players", "matches", "batting_summary", "bowling_summary"}

    if expected_tables.issubset(set(tables["name"].tolist())):
        conn.close()
        return

    frames = _read_and_clean_csvs()
    frames["players"].to_sql("players", conn, if_exists="replace", index=False)
    frames["matches"].to_sql("matches", conn, if_exists="replace", index=False)
    frames["batting"].to_sql("batting_summary", conn, if_exists="replace", index=False)
    frames["bowling"].to_sql("bowling_summary", conn, if_exists="replace", index=False)

    cursor = conn.cursor()
    cursor.execute(
        "CREATE INDEX IF NOT EXISTS idx_players_name ON players(name);"
    )
    cursor.execute(
        "CREATE INDEX IF NOT EXISTS idx_matches_match_id ON matches(match_id);"
    )
    cursor.execute(
        "CREATE INDEX IF NOT EXISTS idx_batting_match_id ON batting_summary(match_id);"
    )
    cursor.execute(
        "CREATE INDEX IF NOT EXISTS idx_batting_batsman ON batting_summary(batsmanName);"
    )
    cursor.execute(
        "CREATE INDEX IF NOT EXISTS idx_bowling_match_id ON bowling_summary(match_id);"
    )
    cursor.execute(
        "CREATE INDEX IF NOT EXISTS idx_bowling_bowler ON bowling_summary(bowlerName);"
    )
    conn.commit()
    conn.close()


def run_query(query: str, params: tuple = ()) -> pd.DataFrame:
    conn = get_connection()
    try:
        return pd.read_sql_query(query, conn, params=params)
    finally:
        conn.close()


def execute_write(query: str, params: tuple = ()) -> None:
    conn = get_connection()
    try:
        conn.execute(query, params)
        conn.commit()
    finally:
        conn.close()
