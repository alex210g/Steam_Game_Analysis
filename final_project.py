import requests
import json
import os

pull_new_data = True
curr_dir = os.path.dirname(__file__)


def pull_genre(genre): 
    #Split the api url for easy combination of parameters. 
    url1 = "https://steamspy.com/api.php?"
    url2 = "request=genre"
    url3 = f"&genre={genre}" 

    url = url1 + url2 + url3
    print(url)

    request_game_data = requests.get(url)

    print(request_game_data.status_code)
    print(request_game_data.text[:300])

    games_dct = json.loads(request_game_data.text) 

    if len(games_dct) > 0: 
        with open(curr_dir +"/" + "data/games.json", "w") as f: 
            json.dump(games_dct, f, indent=4)
    else: 
        print(f"Warning, {genre} was empty")


genre_name = "Action"

if pull_new_data: 
    pull_genre(genre_name)

# for appid, game in games_dct.items(): 
#     print(game["price"], game["appid"])
#     break