## The problem 
Steam is a video game and software retailer that most PC players on Windows and Linux use to get games and connect with friends. 

Steam has sales and consistent discounts throughout the year and I have found myself buying games when they are cheap and have also noticed that there are a lot of games that I have bought to get a good deal that I have still not opened years later. So even though it cost me less than $10, it's straight negative money with no value because I have never used what was purchased. This is something that my friends have encountered as well with Steam sales and deals. So I wanted to assess what games were actually worth your money, and look at each genre to see if some were more valuable than others. 

These were the core questions I wanted to answer: 
1. **What is the cost per hour for paid games?**
2. **What are the most valuable games per genre, and what is the most valuable genre?**
3. **How do reviews scale with cost per hour and genre?**


## How I Solved It
I used the SteamSpy API to get data that it gets from Steam user data. 
For specifics with the code: 
* I saved the raw JSON to a folder within the repo called data. This is then loaded and cleaned to be better handled for CPH and other analysis. 
* I filtered out games that had 0 hours and <=50 reviews.
* Split the data by free vs paid games. Next I sorted paid games by cost per hour (lowest first), free games by median hours(most first), the median cost per hour for each genre, then finally stored that in results.json.
* To sort the data I used sorted(), the reason I used it was that it did not manipulate the original list and it was efficient by using Timsort which after looking into it is a hybrid of merge sort and insertion sort and is O(N log N) worst case and O(n) if the data is already sorted. 

Now there are some free games on Steam, so I handled those separately because they are obviously going to get you the most efficient cost per hour (CPH), because they cost $0, and they do not cost you anything else other than the space on your PC. Another caveat is that I did not use the average hours played to calculate CPH, I used the median to give less weight to the outliers of people who play the games way more or way less than the normal person. My first idea was to somehow create a specific metric that included cost, hours played, and included reviews. I couldn't decide on a good way to do that, so I just decided to show that alongside the other metrics. 

## What I Found

One of the biggest things that I found is that the data changes a lot day to day from the API. So like I mentioned above, that is worth knowing when looking at the analysis. 

**Most and least valuable games**

The biggest finding: 
The unfortunate matter of all of this is that the most-played titles aren't really being "played". The top ones are games that are idle games and ones that are not games at all. Things like Crosshair X which are tools that add a crosshair to your screen, but still get logged as playing time. 

These also end up being the most valuable games, so there is a bit of a caveat there. Most of the least valuable games have a median of only a few minutes, meaning that most owners barely played them. 

**Most valuable paid games (Dec 11 data)**

| Game                       | Price  | Median playtime | Cost per hour | Positive reviews |
| -------------------------- | ------ | --------------- | ------------- | ---------------- |
| YoloMouse – Cursor Changer | $4.99  | 2,525 hrs       | $0.002        | 92.6%            |
| Crosshair X                | $9.99  | 384 hrs         | $0.03         | 93.4%            |
| Melvor Idle                | $3.99  | 73.6 hrs        | $0.05         | 90.0%            |
| Cookie Clicker             | $4.99  | 86.0 hrs        | $0.06         | 96.4%            |
| Love n Dream               | $2.99  | 23.2 hrs        | $0.13         | 76.6%            |

**Least valuable paid games (Dec 11 data)**

| Game                   | Price  | Median playtime | Cost per hour | Positive reviews |
| ---------------------- | ------ | --------------- | ------------- | ---------------- |
| The End of Dyeus       | $14.99 | ~2 min          | $449.70       | 88.4%            |
| Blood Bowl: Death Zone | $29.99 | ~5 min          | $359.88       | 24.9%            |
| The Stone of Madness   | $29.99 | ~12 min         | $149.95       | 76.8%            |
| Blind Drive            | $9.99  | ~4 min          | $149.85       | 96.9%            |
| 3D Math – Ultra        | $4.99  | ~2 min          | $149.70       | 92.3%            |


**Biggest games**
The games that are the biggest and most owned are mostly free games. The first games in 7 of 9 genres (Dec 9) were free games. The average vs the median was also a very big gap. On one game (original Counter-Strike) the average was 190 hours played vs 2.6 for the median. 

Some of the top free games: 
CS:GO (~131 hrs), Team Fortress 2 (~76 hrs), and Dota 2 (~39 hrs). These are all long-running multiplayer games. 

**Median cost per hour**
The best value genre was RPG on Dec 9 and Massively Multiplayer after I added that to the genres that are pulled on Dec 11. Sports was the worst value on both dates. 

| Genre                 | Dec 9 data             | Dec 11 data            |
| --------------------- | ---------------------- | ---------------------- |
| Massively Multiplayer | (Not in pull)          | **$1.49 (best value)** |
| RPG                   | **$1.71 (best value)** | $1.80                  |
| Strategy              | $2.00                  | $2.05                  |
| Simulation            | $2.05                  | $2.21                  |
| Indie                 | $2.19                  | $2.25                  |
| Casual                | $2.24                  | $2.05                  |
| Adventure             | $2.42                  | $2.31                  |
| Action                | $2.72                  | $2.62                  |
| Racing                | $3.24                  | $3.17                  |
| Sports                | **$3.54 (worst)**      | **$4.22 (worst)**      |
**How do reviews scale with cost per hour and genre?**
- **Blind Drive:** 96.9% positive, but it had a 4-minute median while also being among the worst for value. So it seems that the people who actually played it loved it, and others didn't really play it at all. 
- **Blood Bowl: Death Zone:** 24.9% positive and was also among the worst for value. 
- **Sheltered 2:** Top 3 value for several genres and 46% positive reviews. It was cheap per hour, but most people did not like it. 
- **Most of the top value games are well reviewed** 90%+, so the best value games and highest reviewed ones line up well. 

Having separate measures for reviews and cost per hour was more valuable than having a sort of combined statistic like I originally planned because reviews are able to tell you whether people like the game and cost per hour tells you how long it was open on their PC. 

*The games I mentioned may change with every single pull as well.*
## Limitations

I ran into some limitations with the data that SteamSpy has and the owner of the API does go into detail a bit about how they calculate some of their statistics and counts here:

[About - SteamSpy - All the data and stats about Steam games](https://steamspy.com/about)

Some of the data shifts day to day, so I am not sure I would say this is an end all be all set of data, but is more of a good to know. I think it's useful, but to a point. 

39% of games had a median playtime of 0. 

*I found this from a later pull (Dec 13), but SteamSpy sometimes returns empty results for a genre (still status 200). The program detects this, warns, and keeps the last complete dataset instead of overwriting it. 

## What I Learned

The first bug that I hit that was a good learning experience was when I was trying to store each genre pull and ended up overwriting each one. I was saving every iteration of my for loop and then overwriting it with the same save each loop, so only the last genre in my list of genres was actually getting saved.

The fix was pretty simple and I just needed to save after the loop and only save once from a dictionary that saved each with a genre title. 

Next I had print lines showing what the API returned for the return code and even though you can hit it and it will give you a 200 code, it does not mean that it actually gave you data. So making the script check for that was an important add that I did not think about or plan for in the beginning. 

It was also interesting to find out that just because a game was played for a high amount of time, did not mean that it was going to have high positive reviews. Meaning that there may just be a small group of people who really love the game and play it a ton and the masses don't like it, or other things could cause that as well. 

## How to Run

Running the script is simple and the only thing that is worth knowing or changing is the pull_new_data variable at the top of the file. I set this as a manual toggle to pull new data or not so that the API does not rate limit you or freeze you out. Pulling data is only necessary once a day as the API only updates once a day. So change that variable to True to pull new data. 

*There is a comment at the top of the program explaining this clearly. 

## Future Ideas
These are some things that I have considered doing in the future. 

* Expanding beyond the genres that I pulled to about 60,000 games that SteamSpy has, this may include a lot of software that is not games and that is why I limited the current version to only have the genres in it. The 60,000 items would take a lot longer of a pull as well. 
* Expanding to player-voted tags as well, this could expand what games fit into each genre and be more accurate or less accurate based on what players themselves feel a game is. 
* Some non games still make it into my current data, so making sure that every one is filtered out would be interesting as well. This is because they will be tagged with a genre tag that is sort of inaccurate, this is because of the SteamSpy API. 
* I am currently storing each pull of the data as a specific day file, so expanding to historical pulls as well could make this interesting and is possible in the future as more pulls occur. 