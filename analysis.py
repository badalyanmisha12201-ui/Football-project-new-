import numpy as np
import matplotlib.pyplot as plt
from load_data import load_data

data, points = load_data()

print("\nСтатистика АПЛ:")
print("Среднее:", round(np.mean(points), 2))
print("Медиана:", np.median(points))
print("Максимум:", np.max(points))
print("Минимум:", np.min(points))

seasons = sorted(set(row["season"] for row in data))
averages = [
    np.mean([int(row["points"]) for row in data if row["season"] == season])
    for season in seasons
]

plt.figure(figsize=(12, 6))
plt.plot(seasons, averages)
plt.title("Среднее количество очков по сезонам")
plt.xlabel("Сезон")
plt.ylabel("Средние очки")
plt.xticks(rotation=90)
plt.tight_layout()
plt.savefig("charts/points_by_season.png")
plt.show()

teams = ["Arsenal", "Liverpool"]
team_averages = [
    np.mean([int(row["points"]) for row in data if row["team"] == team])
    for team in teams
]

plt.figure(figsize=(8, 5))
plt.bar(teams, team_averages)
plt.title("Среднее количество очков: Arsenal и Liverpool")
plt.ylabel("Средние очки")
plt.tight_layout()
plt.savefig("charts/team_comparison.png")
plt.show()