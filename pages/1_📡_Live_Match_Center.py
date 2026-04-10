import pandas as pd
import streamlit as st

from utils.api_client import fetch_live_matches
from utils.db import initialize_database, run_query


initialize_database()

st.title("📡 Live Match Center")
st.caption("Uses live API if available, otherwise shows the newest local match data.")

live_matches, message = fetch_live_matches()

if live_matches:
    st.success(message)
    st.dataframe(pd.DataFrame(live_matches), width="stretch")
else:
    st.warning(message)
    fallback_df = run_query(
        """
        SELECT team1 || ' vs ' || team2 AS match_name,
               winner,
               margin,
               ground,
               matchDate
        FROM matches
        ORDER BY matchDate DESC
        LIMIT 12;
        """
    )
    st.dataframe(fallback_df, width="stretch")

st.markdown("### Match summary cards")
summary = run_query(
    """
    SELECT COUNT(*) AS total_matches,
           COUNT(DISTINCT winner) AS winning_teams,
           COUNT(DISTINCT ground) AS grounds_used
    FROM matches;
    """
)

col1, col2, col3 = st.columns(3)
col1.metric("Total Matches", int(summary.loc[0, "total_matches"]))
col2.metric("Winning Teams", int(summary.loc[0, "winning_teams"]))
col3.metric("Grounds", int(summary.loc[0, "grounds_used"]))

st.markdown("### Latest results")
results_df = run_query(
    """
    SELECT team1, team2, winner, margin, ground, matchDate
    FROM matches
    ORDER BY matchDate DESC
    LIMIT 8;
    """
)

for _, row in results_df.iterrows():
    st.write(
        f"**{row['team1']} vs {row['team2']}** | Winner: `{row['winner']}` | Margin: `{row['margin']}` | Ground: `{row['ground']}`"
    )
