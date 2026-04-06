import requests

CHESS_API_BASE = "https://api.chess.com/pub"

headers = { "accept": "application/json",
           "User-Agent": "ChessMCPServer/1.0 contact@cheers.pankaj@gmail.com"
           }

def get_player_profile(username):
    """Fetches the profile of a chess player from the Chess.com API."""
    url = f"{CHESS_API_BASE}/player/{username}"
    response = requests.get(url,headers= headers)
    response.raise_for_status()  # Raise an exception for HTTP errors
    return response.json() 
   
    
def get_player_stats(username):
    """Fetches the statistics of a chess player from the Chess.com API."""
    url = f"{CHESS_API_BASE}/player/{username}/stats"
    response = requests.get(url,headers= headers)
    response.raise_for_status()  # Raise an exception for HTTP errors
    return response.json()