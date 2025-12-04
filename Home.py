
import streamlit as st

st.set_page_config(page_title="World Cup Almanac", page_icon="⚽", layout="wide")

st.title("⚽ World Cup Almanac")
st.write(
    """
    Explore every FIFA World Cup from **1962 to 2022**.

    Use the **menu on the left** or click one of the cards below to jump into a section.
    """
)

col1, col2 = st.columns(2)

with col1:
    st.subheader("📜 World Cup Timeline")
    st.write("Browse each tournament from 1962–2022 with stories, winners, and fun facts.")
    st.page_link("pages/1_Tournaments.py", label="Open Timeline →")

    st.markdown("---")

    st.subheader("🏟️ Stadium Explorer")
    st.write("Discover famous World Cup final stadiums and what they’re used for now.")
    st.page_link("pages/2_Stadiums.py", label="Open Stadium Explorer →")

with col2:
    st.subheader("⚽ Fantasy All-Time XI")
    st.write("Pick your dream team, choose a formation, and match it to a manager’s style.")
    st.page_link("pages/3_Fantasy_Squad.py", label="Build Your XI →")

    st.markdown("---")

    st.subheader("🎩 Manager Playbook")
    st.write("Learn how top managers like Guardiola and Klopp think about the game.")
    st.page_link("pages/4_Manager_Playbook.py", label="Open Manager Playbook →")
