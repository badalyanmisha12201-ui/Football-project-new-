import csv
import numpy as np

def load_data():
    with open("data/source.csv", encoding="utf-8") as file:
        data = list(csv.DictReader(file)) # преобразуем данные в список словарей

    print(f"Обработано строк: {len(data)}")

    points = np.array([int(row["points"]) for row in data]) # преобразуем количество очков в массив numpy 
    return data, points

if __name__ == "__main__":
    load_data()