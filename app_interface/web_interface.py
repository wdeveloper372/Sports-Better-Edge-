import streamlit as st

st.write("Welcome to the Edge Calculator!")



team_a = st.text_input("Enter odds for team A (e.g. -110 or +150)")

team_b = st.text_input("Enter odds for team B (e.g. -110 or +150)")


st.write(f"Team A odds: {team_a}")
st.write(f"Team B odds: {team_b}")