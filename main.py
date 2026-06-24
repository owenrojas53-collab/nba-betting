import pandas as pd 
import numpy as np 

print("hello")

urls=["https://www.basketball-reference.com/leagues/NBA_2026_games.html", 
"https://www.basketball-reference.com/leagues/NBA_2026_games-november.html", 
"https://www.basketball-reference.com/leagues/NBA_2026_games-december.html", 
"https://www.basketball-reference.com/leagues/NBA_2026_games-january.html", 
"https://www.basketball-reference.com/leagues/NBA_2026_games-february.html", 
"https://www.basketball-reference.com/leagues/NBA_2026_games-march.html",
"https://www.basketball-reference.com/leagues/NBA_2026_games-april.html",
"https://www.basketball-reference.com/leagues/NBA_2026_games-may.html",
"https://www.basketball-reference.com/leagues/NBA_2026_games-june.html"]

bet=pd.read_csv("nba_2008-2026.csv")
bet2026=bet[bet["season"]==2026].reset_index(drop=True)
print(bet2026.columns.tolist())

print(len(bet2026))
games=[]
for url in urls:
    game=pd.read_html(url)[0]
    games.append(game)

season=pd.concat(games, ignore_index=True)
season.to_csv("2025-2026.csv", index=False)


season=season.rename(columns={
    "Visitor/Neutral": "awayteam",
    "PTS": "awayscore",
    "Home/Neutral": "hometeam",
    "PTS.1": "homescore"
})
print(len(season))

season["homewin"]=np.where(
    season["homescore"]>season["awayscore"],
    1,
    -1
)



season["margin"]=(season["homescore"]-season["awayscore"])*season["homewin"]
season["whos_favored"]=bet2026["whos_favored"]
season["favorite"]=np.where(
    season["whos_favored"]=="home",
    1,
    -1
)
season["spread"]=bet2026["spread"]

season["spreadvar"]=(season["margin"]*season["homewin"])-(season["spread"]*season["favorite"])

print(season[["hometeam", "awayteam", "homescore", "awayscore", "homewin", "margin", "favorite", "spread", "spreadvar"]].head())

averagevar=season["spreadvar"].mean()
print(averagevar)







