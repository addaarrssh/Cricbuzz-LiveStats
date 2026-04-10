import pandas as pd
import streamlit as st

from utils.api_client import fetch_live_matches, fetch_match_scorecard, filter_ipl_matches
from utils.db import initialize_database, run_query


initialize_database()

st.title("🏆 IPL Dashboard")
st.caption("Use a match id to load a scorecard, or check whether the live feed currently includes IPL fixtures.")

st.markdown("### Direct IPL scorecard")
match_id = st.text_input("Enter Cricbuzz match id", value="40381")

if st.button("Load scorecard", width="stretch"):
    scorecard_payload, scorecard_message = fetch_match_scorecard(match_id)
    if scorecard_payload:
        st.success(scorecard_message)

        header = {
            "matchId": scorecard_payload.get("matchHeader", {}).get("matchId", ""),
            "matchDescription": scorecard_payload.get("matchHeader", {}).get("matchDescription", ""),
            "status": scorecard_payload.get("matchHeader", {}).get("status", ""),
            "team1": scorecard_payload.get("matchHeader", {}).get("team1", {}).get("name", ""),
            "team2": scorecard_payload.get("matchHeader", {}).get("team2", {}).get("name", ""),
        }
        st.markdown("#### Match header")
        st.json(header)

        scorecard_rows = []
        for innings in scorecard_payload.get("scoreCard", []):
            scorecard_rows.append(
                {
                    "inningsId": innings.get("inningsId", ""),
                    "batTeam": innings.get("batTeamDetails", {}).get("batTeamName", ""),
                    "score": innings.get("scoreDetails", {}).get("runs", ""),
                    "wickets": innings.get("scoreDetails", {}).get("wickets", ""),
                    "overs": innings.get("scoreDetails", {}).get("overs", ""),
                }
            )

        if scorecard_rows:
            st.markdown("#### Innings summary")
            st.dataframe(pd.DataFrame(scorecard_rows), width="stretch")

        with st.expander("Open raw API response"):
            st.json(scorecard_payload)
    else:
        st.error(scorecard_message)

live_matches, message = fetch_live_matches()
ipl_matches = filter_ipl_matches(live_matches)

if ipl_matches:
    st.success("IPL matches found in the live feed.")
    st.dataframe(pd.DataFrame(ipl_matches), width="stretch")
else:
    if live_matches:
        st.warning("Live feed is available, but no IPL matches were found in the current response.")
    else:
        st.warning(message)

    st.info(
        "The local dataset bundled with this project covers the T20 World Cup, so IPL rows are only available from the API."
    )

st.markdown("### IPL filter rule")
st.code("""Keep rows whose series or match description contains 'IPL' or 'Indian Premier League'.""")

st.markdown("### Recent local T20 matches available in this project")
fallback_df = run_query(
    """
    SELECT team1 || ' vs ' || team2 AS match_name,
           winner,
           margin,
           ground,
           matchDate
    FROM matches
    ORDER BY matchDate DESC
    LIMIT 10;
    """
)
st.dataframe(fallback_df, width="stretch")

st.markdown("### API setup")
st.markdown(
    """
    - `RapidAPI` key
    - Host: `cricbuzz-cricket.p.rapidapi.com`
    - Export both values in Terminal before starting Streamlit
    """
)
