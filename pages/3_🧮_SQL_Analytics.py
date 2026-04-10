import streamlit as st

from sql.queries import QUERY_LIBRARY
from utils.db import initialize_database, run_query


initialize_database()

st.title("🧮 SQL Analytics")
st.caption("Includes 25 ready-made SQL questions adapted to the available cricket dataset.")

selected_query_name = st.selectbox("Choose a SQL question", list(QUERY_LIBRARY.keys()))
selected_query = QUERY_LIBRARY[selected_query_name]

st.markdown("### SQL used")
st.code(selected_query, language="sql")

if st.button("Run selected query", width="stretch"):
    result_df = run_query(selected_query)
    st.dataframe(result_df, width="stretch")

st.markdown("### Custom SQL runner")
custom_query = st.text_area(
    "Write your own SQL query",
    height=180,
    value="SELECT * FROM players LIMIT 10;",
)

if st.button("Run custom SQL", width="stretch"):
    try:
        result_df = run_query(custom_query)
        st.dataframe(result_df, width="stretch")
    except Exception as exc:
        st.error(f"Query failed: {exc}")
