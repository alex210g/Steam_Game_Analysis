from time import sleep

import requests
import json
import os


pull_new_data = False
curr_dir = os.path.dirname(__file__)

genres = ["Action", "Adventure", "Casual", "Indie", "RPG",
          "Simulation", "Sports", "Strategy", "Racing"]

def pull_genre(genre): 
    #Split the api url for easy combination of parameters. 
    url1 = "https://steamspy.com/api.php?"
    url2 = "request=genre"
    url3 = f"&genre={genre}" 
    url = url1 + url2 + url3
    print(url)

    request_game_data = requests.get(url)
    print(request_game_data.status_code)
    games_dct = json.loads(request_game_data.text) 

    return games_dct

if pull_new_data: 
    all_genres = {}
    for genre in genres: 
        games = pull_genre(genre)
        if len(games) > 0: 
            all_genres[genre] = games
        else: 
            print(f"Genre {genre} returned no games.")
        sleep(1) # sleep for 1 second to avoid overloading the api and getting rate limited. 
    if len(all_genres) > 0:
        with open(curr_dir +"/" + "data/games.json", "w") as f: 
            json.dump(all_genres, f, indent=4)
    else: 
        print("No genres returned any games.")

with open(curr_dir + "/data/games.json", "r") as f:
    genres_data = json.load(f)

count_zero_hour_games = 0
games_with_no_reviews = 0
paid_games = []
free_games = []

for genre, games in genres_data.items():
    for appid, game in games.items(): 
        gameID = game['appid']
        title = game['name']
        positive_review_count = game['positive'] 
        negative_review_count = game['negative']
        price = int(game['price'])
        dollars = price / 100
        median_hours = game['median_forever'] / 60

        if median_hours == 0: 
            count_zero_hour_games += 1
            continue 
        cost_per_hour = dollars / median_hours

        if positive_review_count <= 50 or negative_review_count <= 50: 
            games_with_no_reviews += 1
            continue 
        # print(f"{genre}: Price: ${dollars:.2f}, {game['name']} costs ${cost_per_hour:.2f} per hour of gameplay.")

        if dollars == 0: 
            # print(f"{game['name']} is free.")
            free_games.append({'genre': genre, 'appid': gameID, 'name': title, 'positive': positive_review_count, 'negative': negative_review_count, 'price': dollars, 'cost_per_hour': cost_per_hour})
            continue
        paid_games.append({'genre': genre, 'appid': gameID, 'name': title, 'positive': positive_review_count, 'negative': negative_review_count, 'price': dollars, 'cost_per_hour': cost_per_hour})

print(f"# Free Games:", len(free_games), "\n# Paid Games:", len(paid_games), "\n# Games with zero hours played: ", count_zero_hour_games, "\n# Games with 50 or fewer reviews: ", games_with_no_reviews)

for game in free_games: 
    if game['cost_per_hour'] > 100: 
        print(f"{game['name']}s cost per hour is ${game['cost_per_hour']}")
for game in paid_games: 
        if game['cost_per_hour'] > 100: 
            print(f"{game['name']}s cost per hour is ${game['cost_per_hour']}")