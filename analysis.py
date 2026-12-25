import numpy as np
from load_data import load_data

data, points = load_data()

print("\nСтатистика АПЛ:")
print("Среднее количество очков:", round(np.mean(points), 2))
print("Медиана:", np.median(points))
print("Максимум очков:", np.max(points))
print("Минимум очков:", np.min(points))