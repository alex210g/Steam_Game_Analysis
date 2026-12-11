from time import sleep
import requests
import json
import os


pull_new_data = False
curr_dir = os.path.dirname(__file__)

genres = ["Action", "Adventure", "Casual", "Indie", "RPG",
          "Simulation", "Sports", "Strategy", "Racing", "Massively Multiplayer"]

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

        if positive_review_count + negative_review_count <= 50: 
            games_with_no_reviews += 1
            continue 
        
        positive_percentage = (int(positive_review_count) / (int(negative_review_count) + int(positive_review_count))) * 100

        if dollars == 0: 
            free_games.append({'genre': genre, 'appid': gameID, 'name': title, 'positive': positive_review_count, 'negative': negative_review_count, 'price': dollars, 'cost_per_hour': cost_per_hour, 'hours': median_hours, 'positive percentage': positive_percentage})
            continue
        paid_games.append({'genre': genre, 'appid': gameID, 'name': title, 'positive': positive_review_count, 'negative': negative_review_count, 'price': dollars, 'cost_per_hour': cost_per_hour, 'hours': median_hours, 'positive percentage': positive_percentage})

print(f"# Free Games:", len(free_games), "\n# Paid Games:", len(paid_games), "\n# Games with zero hours played: ", count_zero_hour_games, "\n# Games with 50 or fewer reviews: ", games_with_no_reviews)

def sort_games(games, sort_key, reverse=False): 
    return sorted(games, key=lambda x: x[sort_key], reverse=reverse)

sorted_free_games = sort_games(free_games, 'hours', reverse=True)
sorted_paid_games = sort_games(paid_games, 'cost_per_hour') 
sorted_paid_games_worst = sort_games(paid_games, 'cost_per_hour', reverse=True)

def game_list_slicer(games, how_many, label): 
    seen_games = []
    counter = 0 
    print(label)
    for game in games: 
        if counter == how_many: 
            break
        if game["name"] in seen_games: 
            continue
        else: 
            counter += 1
        seen_games.append(game["name"])
        print(f"{game['name']}, has {game['hours']:.2f} hours, {game['positive percentage']:.2f}% positive reviews, and ${game['cost_per_hour']:.2f} cost per hour")

#Paid Games
game_list_slicer(sorted_paid_games, 5, "\nThe 5 most valuable paid games: ")
game_list_slicer(sorted_paid_games_worst, 5, "\nThe 5 least valuable paid games: ")

#Free Games
game_list_slicer(sorted_free_games, 5, "\nThe 5 most valuable free games: ")

for genre in genres: 
    genre_list = []
    for game in sorted_paid_games: 
        if game['genre'] == genre:
            genre_list.append(game)
    game_list_slicer(genre_list, 3, f"\nThe top 3 games of {genre} genre are: ")

