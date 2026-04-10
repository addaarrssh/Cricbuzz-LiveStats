import streamlit as st

from utils.db import execute_write, initialize_database, run_query


initialize_database()

st.title("🛠️ CRUD Manager")
st.caption("Manage player records stored inside the SQLite database.")

st.markdown("### Current players")
players_df = run_query(
    """
    SELECT name, team, playingRole, battingStyle, bowlingStyle
    FROM players
    ORDER BY name
    LIMIT 25;
    """
)
st.dataframe(players_df, width="stretch")

tab1, tab2, tab3 = st.tabs(["Create", "Update", "Delete"])

with tab1:
    st.subheader("Add a player")
    with st.form("create_player_form"):
        name = st.text_input("Player name")
        team = st.text_input("Team")
        role = st.text_input("Playing role")
        batting_style = st.text_input("Batting style")
        bowling_style = st.text_input("Bowling style")
        description = st.text_area("Description")
        submitted = st.form_submit_button("Add player")

    if submitted:
        if not name.strip():
            st.error("Player name is required.")
        else:
            execute_write(
                """
                INSERT INTO players (name, team, image, battingStyle, bowlingStyle, playingRole, description)
                VALUES (?, ?, '', ?, ?, ?, ?);
                """,
                (name, team, batting_style, bowling_style, role, description),
            )
            st.success("Player added successfully. Refresh the page to see updated data.")

with tab2:
    st.subheader("Update a player role")
    update_name = st.text_input("Player name to update")
    new_role = st.text_input("New role")
    if st.button("Update player", width="stretch"):
        if not update_name.strip():
            st.error("Player name is required.")
        else:
            execute_write(
                """
                UPDATE players
                SET playingRole = ?
                WHERE name = ?;
                """,
                (new_role, update_name),
            )
            st.success("Player updated successfully.")

with tab3:
    st.subheader("Delete a player")
    delete_name = st.text_input("Player name to delete")
    if st.button("Delete player", width="stretch"):
        if not delete_name.strip():
            st.error("Player name is required.")
        else:
            execute_write(
                """
                DELETE FROM players
                WHERE name = ?;
                """,
                (delete_name,),
            )
            st.success("Player deleted successfully.")
