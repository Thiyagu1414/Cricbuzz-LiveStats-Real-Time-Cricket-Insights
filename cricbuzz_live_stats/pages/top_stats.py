import streamlit as st
import pandas as pd
from api import search_player,get_player_bat_info,get_player_bowl_info

st.set_page_config(page_title="Cricket Player Statistics", layout="wide")



# ---------------- MAIN TITLE ----------------
st.title("👤 Cricket Player Statistics")

st.subheader("🔍 Search for a Player")

col1, col2 = st.columns([4, 1])
with col1:
    player_name = st.text_input(
        "Enter player name:",
        placeholder="e.g., Virat Kohli, KL Rahul, MS Dhoni"
    )
with col2:
    st.markdown("<br>", unsafe_allow_html=True)
    search = st.button("🔍 Search")

# ---------------- ABOUT SECTION ----------------
st.markdown("---")
st.subheader("📱 About This Dashboard")

st.info("""
**Player Stats Page:**
- Search any cricket player  
- Career statistics across formats  
- Comprehensive player profiles  
- No biography section (to save API calls)

Perfect for learning **Python + API integration + Database operations! 🚀**
""")

# ---------------- PLAYER PROFILE (STATIC DEMO DATA) ----------------
if search :
    response = search_player(player_name)

    st.markdown("---")
    st.header(f"📊 {response['name']} - Player Profile")

    col1, col2 = st.columns([1, 4])
    with col1:
        st.image(
            response['image'],
            width=120
        )

    with col2:
        st.subheader(response['name'])
        st.caption(f"Nickname: {response['nickName']}")

    # ---------------- TABS ----------------
    tab1, tab2, tab3 = st.tabs(
        ["👤 Profile", "🏏 Batting Stats", "⚡ Bowling Stats"]
    )

    # ---------------- PROFILE TAB ----------------
    with tab1:
        st.subheader("🎯 Personal Information")

        c1, c2, c3 = st.columns(3)

        with c1:
            st.markdown(f"### 🏏 Cricket Details")
            st.write(f"**Role: {response['role']}")
            st.write(f"**Batting: {response['bat']}")
            st.write(f"**Bowling: {response['bowl']}")
            st.write(f"**International Team:  {response['intlTeam']}")

        with c2:
            st.markdown("### 📍 Personal Details")
            st.write(f"**Date of Birth:  {response['DoBFormat']}")
            st.write(f"**Birth Place:  {response['birthPlace']}")

        with c3:
            st.markdown("### 🏆 Teams Played For")
            teams = []
            for i in response['teamNameIds']:
                teams.append(i['teamName'])
            for team in teams:
                st.write(f"• {team}")

        st.markdown(
            f"[🔗 Full Profile: Cricbuzz]({response['appIndex']['webURL']})"
        )

        st.checkbox("Show Raw Player Data")

    # ---------------- BATTING TAB ----------------
    with tab2:
        st.subheader("🏏 Batting Statistics")
        bat_info = get_player_bat_info(response['id']).json()
        batting_stats = pd.DataFrame({
            "Format": bat_info['headers'][1:],
            "Matches": bat_info['values'][0]['values'][1:],
            "Runs": bat_info['values'][2]['values'][1:],
            "Average": bat_info['values'][5]['values'][1:],
            "Strike Rate": bat_info['values'][6]['values'][1:],
            "100s": bat_info['values'][12]['values'][1:],
            "50s": bat_info['values'][11]['values'][1:]
        })

        st.dataframe(batting_stats, use_container_width=True)

    # ---------------- BOWLING TAB ----------------
    with tab3:
        st.subheader("⚡ Bowling Statistics")
        bowl_info = get_player_bowl_info(response['id']).json()
        bowling_stats = pd.DataFrame({
            "Format": bowl_info['headers'][1:],
            "Matches": bat_info['values'][0]['values'][1:],
            "Wickets": bat_info['values'][5]['values'][1:],
            "Best": bat_info['values'][9]['values'][1:],
            "Economy": bat_info['values'][7]['values'][1:]
        })

        st.dataframe(bowling_stats, use_container_width=True)
