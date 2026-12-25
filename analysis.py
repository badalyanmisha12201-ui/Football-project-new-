import numpy as np
import matplotlib.pyplot as plt
from load_data import load_data

data, points = load_data()

print("\nСтатистика АПЛ:")
print("Среднее:", round(np.mean(points), 2)) 
print("Медиана:", np.median(points))
print("Максимум:", np.max(points))
print("Минимум:", np.min(points))

# График 1: среднее количество очков по сезонам
seasons = sorted(set(row["season"] for row in data)) # cсобирает все сезоны из таблицы и сортирует их по возрастанию
averages = [
    np.mean([int(row["points"]) for row in data if row["season"] == season])
    for season in seasons
] # среднее количество очков для каждого сезона
# строка 15 вычисляет среднее количество очков для каждого сезона 

plt.figure(figsize=(12, 6)) # обложка графика с размером 12 на 6 дюймов
plt.plot(seasons, averages) # строит график средних очков по сезонам
plt.title("Среднее количество очков по сезонам") # заголовок графика
plt.xlabel("Сезон") # метка оси X
plt.ylabel("Средние очки") # метка оси Y
plt.xticks(rotation=90) # поворот меток оси X на 90 градусов
plt.tight_layout() # автоматически настраивает расположение элементов графика
plt.savefig("charts/points_by_season.png") # сохраняет график в файл
plt.show() # отображает график на экране

# График 2: сравнение команд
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

# График 3: гистограмма распределения очков команд
all_points = [int(row["points"]) for row in data] # создает список всех очков команд из данных

plt.figure(figsize=(10, 6))
plt.hist(all_points, bins=15, edgecolor="black")
plt.title("Распределение очков команд")
plt.xlabel("Количество очков")
plt.ylabel("Количество команд")
plt.tight_layout()
plt.savefig("charts/points_distribution.png")
plt.show()

# График 4: забитые и пропущенные голы по сезонам
seasons = sorted(set(row["season"] for row in data))

goals_for_avg = [
    np.mean([int(row["goals_for"]) for row in data if row["season"] == season])
    for season in seasons
]

goals_against_avg = [
    np.mean([int(row["goals_against"]) for row in data if row["season"] == season])
    for season in seasons
]

plt.figure(figsize=(12, 6))
plt.plot(seasons, goals_for_avg, label="Забитые голы")
plt.plot(seasons, goals_against_avg, label="Пропущенные голы")

plt.title("Среднее количество забитых и пропущенных голов по сезонам")
plt.xlabel("Сезон")
plt.ylabel("Среднее количество голов")
plt.xticks(rotation=90)
plt.legend()
plt.tight_layout()
plt.savefig("charts/goals_comparison.png")
plt.show()