import pandas as pd 
import numpy as np 
print("iluvjan")
data=pd.read_csv("nba_2008-2026.csv")
data=data.rename(columns={
    "score_home":"homescore",
    "score_away":"awayscore"
})
data["homewin"]=np.where(
    data["homescore"]>data["awayscore"],
    1,
    -1
)

data["margin"]=(data["homescore"]-data["awayscore"])*data["homewin"]
data["favorite"]=np.where(
    data["whos_favored"]=="home",
    1,
    -1
)
data["spreadvar"]=(data["margin"]*data["homewin"])-(data["spread"]*data["favorite"])
averagevar=data["spreadvar"].mean()
print(averagevar)




