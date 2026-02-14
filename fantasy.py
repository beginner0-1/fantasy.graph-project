import pandas as pd 
import matplotlib.pyplot as plt

players = pd.read_csv("players.csv")
matchs  = pd.read_csv("match.csv")

pd.set_option('display.max_columns',None)
pd.set_option('display.width',None)
pd.set_option('display.max_colwidth',None)
print(players)
print("\nplayers impact towards the game 🤔\n")

def calculate_player_score(row):
    if row["Role"] =="Batsman":
        return row["Runs"] * 0.6  + row["StrikeRate"]
    elif row["Role"] == "Bowler" :
        return row["Wickets"]  * 0.7 + (10 - row["Economy"]) *0.3
    else :
        return 0    

players["Impactscore"]  = players.apply(calculate_player_score, axis=1) 
print(players[["Player","Team","Impactscore"]])

team_strength = players.groupby("Team")["Impactscore"].sum()
print("\nteam strength 👀\n")
print(team_strength)

total_strength = team_strength.sum()
win_percentage = (team_strength / total_strength) * 100
print("\nwinnig % of the teams ✅\n")
print(win_percentage)

fig ,axs =plt.subplots(2 , 2, figsize=(12 ,8))

# color mapping
team_colors =[]
for team in team_strength.index:
    if team =="India":
        team_colors.append("skyblue")
    else :
        team_colors.append("lightgreen")   

#Team strength

axs[0 ,0].bar(team_strength.index,team_strength.values,color=team_colors)
axs[0 ,0].set_title("Team strength 💪🏻")
axs[0 ,0].set_ylabel("Impact Score")

#win probability

axs[0 ,1].bar(win_percentage.index ,win_percentage.values,color=team_colors)
axs[0 ,1].set_title("Win Probability (%)💯")
axs[0 ,1].set_ylim(0, 100)

for i,v in enumerate(win_percentage.values):
    axs[0, 1].text(i,v +2,f"{v:1f}%", ha='center', fontsize=10, fontweight='bold')


# 🔥 Top 5 players (Ranking Colors)

top_players = players.sort_values("Impactscore", ascending=False).head(5)

rank_colors = ["gold", "silver", "#cd7f32", "hotpink", "red"]

axs[1, 0].bar(top_players["Player"],
              top_players["Impactscore"],
              color=rank_colors)

axs[1, 0].set_title("Top 5 Impact Players 🤩")
axs[1, 0].tick_params(axis='x', rotation=45)

# Add score labels on top
for i, v in enumerate(top_players["Impactscore"]):
    axs[1, 0].text(i, v + 2,
                   f"{v:.1f}",
                   ha='center',
                   fontweight='bold')


#batting strength

batting_strength = players.groupby("Team")["Runs"].sum()
axs[1 ,1].bar(batting_strength.index,batting_strength.values,color=team_colors)
axs[1 ,1].set_title("batting strength 👀(Total Runs)")

plt.suptitle("🏏 India vs Pakistan Match Analytics Dashboard",fontsize=16, fontweight="bold")
plt.tight_layout()
plt.show()