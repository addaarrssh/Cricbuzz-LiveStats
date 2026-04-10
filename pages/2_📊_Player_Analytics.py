import streamlit as st

from utils.db import initialize_database, run_query


initialize_database()

st.title("📊 Player Analytics")

top_batters = run_query(
    """
    SELECT batsmanName,
           SUM(runs) AS total_runs,
           ROUND(AVG(runs), 2) AS average_runs,
           ROUND(AVG(SR), 2) AS average_sr
    FROM batting_summary
    GROUP BY batsmanName
    ORDER BY total_runs DESC
    LIMIT 10;
    """
)

top_bowlers = run_query(
    """
    SELECT bowlerName,
           SUM(wickets) AS total_wickets,
           ROUND(AVG(economy), 2) AS average_economy
    FROM bowling_summary
    GROUP BY bowlerName
    ORDER BY total_wickets DESC, average_economy ASC
    LIMIT 10;
    """
)

team_runs = run_query(
    """
    SELECT teamInnings AS team,
           SUM(runs) AS total_runs
    FROM batting_summary
    GROUP BY teamInnings
    ORDER BY total_runs DESC;
    """
)

col1, col2 = st.columns(2)
with col1:
    st.subheader("Top Batters")
    st.dataframe(top_batters, width="stretch")
with col2:
    st.subheader("Top Bowlers")
    st.dataframe(top_bowlers, width="stretch")

st.subheader("Team Runs")
st.bar_chart(team_runs.set_index("team"))

st.subheader("Find a player")
player_name = st.text_input("Search by player name")

if player_name:
    player_info = run_query(
        """
        SELECT name, team, playingRole, battingStyle, bowlingStyle
        FROM players
        WHERE name LIKE ?
        ORDER BY name;
        """,
        (f"%{player_name}%",),
    )
    batting_info = run_query(
        """
        SELECT batsmanName,
               SUM(runs) AS total_runs,
               COUNT(*) AS innings,
               ROUND(AVG(SR), 2) AS avg_sr
        FROM batting_summary
        WHERE batsmanName LIKE ?
        GROUP BY batsmanName;
        """,
        (f"%{player_name}%",),
    )
    bowling_info = run_query(
        """
        SELECT bowlerName,
               SUM(wickets) AS total_wickets,
               COUNT(*) AS spells,
               ROUND(AVG(economy), 2) AS avg_economy
        FROM bowling_summary
        WHERE bowlerName LIKE ?
        GROUP BY bowlerName;
        """,
        (f"%{player_name}%",),
    )

    st.markdown("### Player profile")
    st.dataframe(player_info, width="stretch")
    st.markdown("### Batting summary")
    st.dataframe(batting_info, width="stretch")
    st.markdown("### Bowling summary")
    st.dataframe(bowling_info, width="stretch")
