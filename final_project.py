from time import sleep
import requests
import json
import os
from datetime import date




###########################################
#ANDY CHANGE pull_new_data to TRUE TO PULL NEW DATA
pull_new_data = False
# False lets the script run without pulling new data. 
# True pulls new data from the api and the script will use that. 
###########################################

today = date.today()

curr_dir = os.path.dirname(__file__)

#list of genres to use for pulls and storing each one separately. 
genres = ["Action", "Adventure", "Casual", "Indie", "RPG","Simulation", "Sports", "Strategy", "Racing", "Massively Multiplayer"]

def pull_genre(genre): 
    #Split the api url for easy combination of parameters. 
    base_url = "https://steamspy.com/api.php?"
    request_type = "request=genre"
    genre_param = f"&genre={genre}" 
    url = base_url + request_type + genre_param
    print(url)

    request_game_data = requests.get(url)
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

    ## This handles incomplete data and genres returning empty. I decded to now overwrite the data if it returns incomplete instead of only have say 4-5 genres to analyze. So if not all genres return data, the original data will be used from the last complete pull. 
    if len(all_genres) == len(genres):
        # Save the lastest pull (this is the file always used below)
        with open(curr_dir +"/" + "data/games.json", "w") as f: 
            json.dump(all_genres, f, indent=4)

        #Save a dated archive copy so earlier pulls are never fully overwritten
        with open(curr_dir +"/" + f"data/games_{today}.json", "w") as f: 
            json.dump(all_genres, f, indent=4)
    else:
        print("Not every genre returned games, so the saved data was not replaced.")

with open(curr_dir + "/data/games.json", "r") as f:
    genres_data = json.load(f)

count_zero_hour_games = 0
low_review_games = 0
paid_games = []
free_games = []

for genre, games in genres_data.items():
    for appid, game in games.items(): 
        game_id = game['appid']
        title = game['name']
        positive_review_count = game['positive'] 
        negative_review_count = game['negative']
        price_cents = int(game['price'])
        price_dollars = price_cents / 100
        median_hours = game['median_forever'] / 60

        if median_hours == 0: 
            count_zero_hour_games += 1
            continue 
        cost_per_hour = price_dollars / median_hours

        if positive_review_count + negative_review_count <= 50: 
            low_review_games += 1
            continue 
        
        positive_percentage = ((positive_review_count) / ((negative_review_count) + (positive_review_count))) * 100

        if price_dollars == 0: 
            free_games.append({'genre': genre, 'appid': game_id, 'name': title, 'positive': positive_review_count, 'negative': negative_review_count, 'price': price_dollars, 'cost_per_hour': cost_per_hour, 'hours': median_hours, 'positive_percentage': positive_percentage})
            continue
        paid_games.append({'genre': genre, 'appid': game_id, 'name': title, 'positive': positive_review_count, 'negative': negative_review_count, 'price': price_dollars, 'cost_per_hour': cost_per_hour, 'hours': median_hours, 'positive_percentage': positive_percentage})

print(f"# Free Games:", len(free_games), "\n# Paid Games:", len(paid_games), "\n# Games with zero hours played: ", count_zero_hour_games, "\n# Games with 50 or fewer reviews: ", low_review_games)

def sort_games(games, sort_key, reverse=False): 
    return sorted(games, key=lambda x: x[sort_key], reverse=reverse)

sorted_free_games = sort_games(free_games, 'hours', reverse=True)
sorted_paid_games = sort_games(paid_games, 'cost_per_hour') 
sorted_paid_games_worst = sort_games(paid_games, 'cost_per_hour', reverse=True)

def print_top_games(games, how_many, label): 
    seen_game_names = []
    top_games_dicts = []
    counter = 0 
    print(label)

    for game in games: 
        if counter == how_many: 
            break
        if game["name"] in seen_game_names: 
            continue 
        counter += 1
        seen_game_names.append(game["name"])
        print(f"{game['name']}, has {game['hours']:.2f} hours, {game['positive_percentage']:.2f}% positive reviews, and ${game['cost_per_hour']:.4f} cost per hour")

        top_games_dicts.append(game)
    return top_games_dicts

#Paid Games
most_valuable_paid = print_top_games(sorted_paid_games, 5, "\nThe 5 most valuable paid games: ")
least_valuable_paid = print_top_games(sorted_paid_games_worst, 5, "\nThe 5 least valuable paid games: ")

#Free Games
most_valuable_free = print_top_games(sorted_free_games, 5, "\nThe 5 most valuable free games: ")

genre_medians = {}
genre_top_3 = {}

for genre in genres: 
    genre_list = []
    for game in sorted_paid_games: 
        if game['genre'] == genre:
            genre_list.append(game)

    genre_length = len(genre_list)
    
    if genre_length > 0: 
        #genre_list is already sorted. So this takes the median. [genre_length] acts as a calculated index to achieve the desired index to calculate the median. Handles both even and odd lengths.  
        genre_median = (genre_list[genre_length // 2]['cost_per_hour'] + genre_list[(genre_length - 1) // 2]['cost_per_hour']) / 2
        genre_medians[genre] = round(genre_median, 2)
    else: 
        continue

    genre_top_3[genre] = print_top_games(genre_list, 3, f"\nThe top 3 games of {genre} genre are: ")

    print(f"{genre} Median Cost Per Hour: ${genre_median:.2f}")


steam_analysis_results = {
    "summary": {
        "count_zero_hour_games": count_zero_hour_games,
        "low_review_games":low_review_games,
        "paid_games": len(paid_games),
        "free_games": len(free_games)
    },
    "genre_medians": genre_medians,
    "most_valuable_paid": most_valuable_paid,
    "least_valuable_paid": least_valuable_paid,
    "most_valuable_free": most_valuable_free,
    "genre_top_3": genre_top_3,
    }

with open(curr_dir +"/" + "results.json", "w") as f: 
    json.dump(steam_analysis_results, f, indent=4)
