import requests
import requests
import os

API_KEY = os.getenv("RAPIDAPI_KEY")
HOST = "cricbuzz-cricket.p.rapidapi.com"

HEADERS = {
	"x-rapidapi-key": "52d48b69cdmsh5d698bca20a25f1p196aabjsn09a40a6c424e",
	"x-rapidapi-host": "cricbuzz-cricket.p.rapidapi.com"
}
BASE_URL = "https://cricbuzz-cricket.p.rapidapi.com"


def get_live_matches():
    url = f"{BASE_URL}/matches/v1/live"
    return requests.get(url, headers=HEADERS).json()


def get_scorecard(match_id):
    url = f"{BASE_URL}/mcenter/v1/{match_id}/scard"
    return requests.get(url, headers=HEADERS).json()


def search_player(player_id):
    url = "https://cricbuzz-cricket.p.rapidapi.com/stats/v1/player/search"
    querystring = {"plrN":player_id}
    response = requests.get(url, headers=HEADERS, params=querystring)
    player_id = response.json()['player'][0]['id']
    url = f"{BASE_URL}/stats/v1/player/{player_id}"
    return requests.get(url, headers=HEADERS).json()

def get_info(match_id):
    url = f"https://cricbuzz-cricket.p.rapidapi.com/mcenter/v1/{match_id}"
    return requests.get(url, headers=headers)



import pandas as pd
import streamlit as st
url = "https://cricbuzz-cricket.p.rapidapi.com/matches/v1/live"

url = "https://cricbuzz-cricket.p.rapidapi.com/stats/v1/players/trending"
url = "https://cricbuzz-cricket.p.rapidapi.com/stats/v1/player/trending"


url = "https://cricbuzz-cricket.p.rapidapi.com/stats/v1/player/search"
url = "https://cricbuzz-cricket.p.rapidapi.com/matches/v1/live"

headers = {
	"x-rapidapi-key": "52d48b69cdmsh5d698bca20a25f1p196aabjsn09a40a6c424e",
	"x-rapidapi-host": "cricbuzz-cricket.p.rapidapi.com"
}

# response = requests.get(url, headers=headers)

# print(response.json())



# # querystring = {"plrN":"Virat Kohli"}


# headers = {
# 	"x-rapidapi-key": "52d48b69cdmsh5d698bca20a25f1p196aabjsn09a40a6c424e",
# 	"x-rapidapi-host": "cricbuzz-cricket.p.rapidapi.com"
# }

# # response = requests.get(url, headers=headers, params=querystring)
# # #response = requests.get(url, headers=headers)

# # #print(response.json())

# import json

# pretty_json = json.dumps(response.json(), indent=4)

# print(pretty_json)



data = get_live_matches()
print(data)
matches = []
for t in data.get("typeMatches", []):
    for s in t.get("seriesMatches", []):
        if "seriesAdWrapper" in s:
            for m in s["seriesAdWrapper"]["matches"]:
                matches.append({
                    "match_id": m["matchInfo"]["matchId"],
                    "match": f'{m["matchInfo"]["team1"]["teamName"]} vs {m["matchInfo"]["team2"]["teamName"]}',
                    'seriesName': f'{m["matchInfo"]['seriesName']}',
                    'match': f'{m["matchInfo"]['matchDesc']}',
                    'format': f'{m["matchInfo"]['matchFormat']}',
                    'venue': f'{m["matchInfo"]['venueInfo']['ground']}',
                    'city': f'{m["matchInfo"]['venueInfo']['city']}',
                    'status': f'{m["matchInfo"]['status']}'
                })

df = pd.DataFrame(matches)
print(df)
match = st.selectbox("Select a Match", df["match"])
match_data = df[df["match"] == match].iloc[0,:].to_list()
print(match_data)
# # print(data)

# import json

# pretty_json = json.dumps(data, indent=4)

# # print(pretty_json)


# scorecard = get_scorecard(match_data[0])
# print(scorecard['scorecard'][0]['batteamname'])

g_info = get_info(match_data[0])

import json

pretty_json = json.dumps(g_info, indent=4)
print(pretty_json)


with open("scorecard.json", "w", encoding="utf-8") as f:
    json.dump(json.loads(pretty_json), f, indent=4)