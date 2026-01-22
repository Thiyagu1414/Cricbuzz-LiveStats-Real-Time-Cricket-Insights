import pandas as pd


# ---------------- BATTING STATS API ----------------
def get_batting_stats():
    """
    Simulates an API / Database response for batting statistics
    """
    data = {
        "player_name": [
            "Sachin Tendulkar",
            "Jacques Kallis",
            "Ricky Ponting",
            "Rahul Dravid",
            "Joe Root",
            "Virat Kohli",
            "Kumar Sangakkara"
        ],
        "matches": [200, 166, 168, 164, 158, 111, 134],
        "runs": [15921, 13289, 13378, 13288, 13543, 8676, 12400],
        "average": [53.79, 55.37, 51.85, 52.31, 51.30, 49.15, 57.40],
        "strike_rate": [86.23, 72.89, 80.39, 71.24, 88.12, 93.25, 78.86],
        "hundreds": [51, 45, 41, 36, 33, 29, 38],
        "fifties": [68, 58, 62, 63, 60, 29, 52]
    }

    return pd.DataFrame(data)


# ---------------- BOWLING STATS API ----------------
def get_bowling_stats():
    """
    Simulates an API / Database response for bowling statistics
    """
    data = {
        "player_name": [
            "Muttiah Muralitharan",
            "Anil Kumble",
            "Shane Warne",
            "Glenn McGrath",
            "Wasim Akram",
            "Dale Steyn"
        ],
        "matches": [133, 132, 145, 124, 104, 93],
        "balls": [44000, 40850, 40705, 38000, 35000, 18421],
        "runs_conceded": [18000, 17600, 17995, 14500, 14000, 10077],
        "wickets": [800, 619, 708, 563, 502, 439]
    }

    return pd.DataFrame(data)
