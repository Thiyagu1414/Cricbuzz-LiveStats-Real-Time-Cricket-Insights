import requests
import os

API_KEY = os.getenv("RAPIDAPI_KEY")
HOST = "cricbuzz-cricket.p.rapidapi.com"

HEADERS = {
	"x-rapidapi-key": "52d48b69cdmsh5d698bca20a25f1p196aabjsn09a40a6c424e",
	"x-rapidapi-host": "cricbuzz-cricket.p.rapidapi.com"
}

HEADERS = {
	"x-rapidapi-key": "4fd85ad854mshfd7ec5421ced114p1ed0d8jsn8e3e349e3c0e",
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
    return requests.get(url, headers=HEADERS)

def get_player_bat_info(player_id):
    url = f"https://cricbuzz-cricket.p.rapidapi.com/stats/v1/player/{player_id}/batting"
    return requests.get(url, headers=HEADERS)

def get_player_bowl_info(player_id):
    url = f"https://cricbuzz-cricket.p.rapidapi.com/stats/v1/player/{player_id}/bowling"
    return requests.get(url, headers=HEADERS)


aa = get_player_bat_info(576).json()
print(aa)
import json

pretty_json = json.dumps(aa, indent=4)
print(pretty_json)