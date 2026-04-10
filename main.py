from pathlib import Path

import streamlit as st

from utils.db import initialize_database


PROJECT_ROOT = Path(__file__).parent


def configure_page() -> None:
    st.set_page_config(
        page_title="Cricbuzz LiveStats",
        page_icon="🏏",
        layout="wide",
        initial_sidebar_state="expanded",
    )


def render_home() -> None:
    st.title("🏏 Cricbuzz LiveStats")
    st.subheader("Cricket scorecards, player stats, and SQL analytics")

    st.markdown(
        """
        This project is a Streamlit dashboard built around cricket match data.
        It uses:

        - `Python` for logic and data handling
        - `SQLite` for the database
        - `SQL` for analytics
        - `Streamlit` for the web app
        - An optional API hook for live match data
        """
    )

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Players", "219")
    col2.metric("Matches", "45")
    col3.metric("Batting Rows", "699")
    col4.metric("Bowling Rows", "500")

    st.markdown("### What you can open from the sidebar")
    st.markdown(
        """
        - `Live Match Center`: recent matches and live feed support
        - `IPL Dashboard`: direct scorecard lookup and IPL match filtering
        - `Player Analytics`: top batters, bowlers, teams, and charts
        - `SQL Analytics`: ready-made SQL questions and a custom query runner
        - `CRUD Manager`: add, update, and delete player records
        """
    )

    st.info(
        "If no API key is configured, the app falls back to the local dataset."
    )

    st.markdown("### Project folder")
    st.code(str(PROJECT_ROOT))


def main() -> None:
    configure_page()
    initialize_database()
    render_home()


if __name__ == "__main__":
    main()
