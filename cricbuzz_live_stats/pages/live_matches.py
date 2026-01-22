import streamlit as st
import pandas as pd
from api import get_live_matches, get_scorecard, get_info

# ---------------- MAIN PAGE ----------------
st.title("🐦 Cricbuzz Live Match Dashboard")
data = get_live_matches()
matches = []
for t in data.get("typeMatches", []):
    for s in t.get("seriesMatches", []):
        if "seriesAdWrapper" in s:
            for m in s["seriesAdWrapper"]["matches"]:
                matches.append({
                    "match_id": m["matchInfo"]["matchId"],
                    "match": f'{m["matchInfo"]["team1"]["teamName"]} vs {m["matchInfo"]["team2"]["teamName"]}',
                    'seriesName': f'{m["matchInfo"]['seriesName']}',
                    'matchDesc': f'{m["matchInfo"]['matchDesc']}',
                    'format': f'{m["matchInfo"]['matchFormat']}',
                    'venue': f'{m["matchInfo"]['venueInfo']['ground']}',
                    'city': f'{m["matchInfo"]['venueInfo']['city']}',
                    'status': f'{m["matchInfo"]['status']}',
                    'state': f'{m["matchInfo"]['state']}'
                })

df = pd.DataFrame(matches)

match = st.selectbox("Select a Match", df["match"])
match_data = df[df["match"] == match].iloc[0,:].to_list()
print(match_data)

scorecard = get_scorecard(match_data[0])

g_info  = get_info(match_data[0])

# match = st.selectbox(
#     "Select a Match",
#     ["Bhimavaram Bulls vs Tungabhadra Warriors"]
# )

# ---------------- MATCH DETAILS ----------------
st.subheader(match)
st.caption(f"🏆 Series: {match_data[2]}")


st.write(f"📌 **Match:** {match_data[3]}")
st.write(f"🏆 **Format:** {match_data[4]}")
st.write(f"📍 **Venue:** {match_data[5]}")
st.write(f"🏙 **City:** {match_data[6]}")
st.write(f"⏳ **Status:** {match_data[7]}")
st.write(f"⏳ **State:** {match_data[8]}")

# ---------------- CURRENT SCORE ----------------
st.markdown("### 📊 Current Score")
c1, c2 = st.columns(2)

c1.info(f"{scorecard['scorecard'][0]['batteamname']}")
c1.success(f"Innings 1 : {scorecard['scorecard'][0]['score']}/{scorecard['scorecard'][0]['wickets']} ({scorecard['scorecard'][0]['overs']}) overs")
try :
    c2.info(f"{scorecard['scorecard'][1]['batteamname']}")
    c2.success(f"Innings 2 : {scorecard['scorecard'][1]['score']}/{scorecard['scorecard'][1]['wickets']} ({scorecard['scorecard'][1]['overs']}) overs")
except :
    pass
# ---------------- SCORECARD BUTTON ----------------
# st.markdown("### 📋 Detailed Scorecard")
# if st.button("🔍 Load Full Scorecard"):
#     st.success("Scorecard Loaded")

# ---------------- MATCH SUMMARY ----------------
st.markdown("### 📊 Match Summary")

c1, c2, c3 = st.columns(3)
c1.info("**Match:** 9th Match")
c2.success("**Winner:** -")
c3.info("**Toss:** Bengaluru Blasters")

c4, c5, c6 = st.columns(3)
c4.info(f"Format: {match_data[4]}")
c5.success(f"Margin: {' '.join(scorecard['status'].split(' ')[-2:])}")
c6.info("**Decision:** Bowling")

st.info(f"Status: {scorecard['status']}")

# ---------------- INNINGS 1 ----------------
st.markdown("## 🏏 Innings 1: Shivamogga Lions")
st.caption("Bowling: Bengaluru Blasters")

i1c1, i1c2, i1c3, i1c4 = st.columns(4)
i1c1.metric("Score", "62/6")
i1c2.metric("Overs", "6.0")
i1c3.metric("Run Rate", "10.33")
i1c4.metric("Extras", "5")

# Batting Scorecard
batting_1 = pd.DataFrame({
    "Batsman": ["Aneeshwar Gautam", "Nihal Ullal", "Hardik Raj"],
    "Runs": [1, 31, 3],
    "Balls": [5, 12, 3],
    "4s": [0, 3, 0],
    "6s": [0, 3, 0],
    "Strike Rate": [20.0, 258.33, 100.0],
    "Status": ["b Shubhang Hegde", "c LR Chethan", "st Suraj Ahuja"]
})

st.subheader("🏏 Batting Scorecard")
st.dataframe(batting_1, use_container_width=True)

# Bowling Scorecard
bowling_1 = pd.DataFrame({
    "Bowler": ["Vidyadhar Patil", "Naveen MG", "Shubhang Hegde"],
    "Overs": [1, 2, 2],
    "Maidens": [0, 0, 0],
    "Runs": [16, 32, 7],
    "Wickets": [0, 1, 3],
    "Economy": [16.0, 16.0, 3.5],
    "Wides": [0, 3, 0],
    "No Balls": [0, 0, 0]
})

st.subheader("⚡ Bowling Scorecard")
st.dataframe(bowling_1, use_container_width=True)

# ---------------- INNINGS 2 ----------------
st.markdown("## 🏏 Innings 2: Bengaluru Blasters")
st.caption("Bowling: Shivamogga Lions")

i2c1, i2c2, i2c3, i2c4 = st.columns(4)
i2c1.metric("Score", "24/0")
i2c2.metric("Overs", "1.2")
i2c3.metric("Run Rate", "18.00")
i2c4.metric("Extras", "1")

batting_2 = pd.DataFrame({
    "Batsman": ["LR Chethan", "Rohan Patil"],
    "Runs": [16, 7],
    "Balls": [6, 2],
    "4s": [1, 0],
    "6s": [2, 1],
    "Strike Rate": [266.67, 350.00],
    "Status": ["Batting", "Batting"]
})

st.subheader("🏏 Batting Scorecard")
st.dataframe(batting_2, use_container_width=True)
