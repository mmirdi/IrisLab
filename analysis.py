import os
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split

# 1. Читаем таблицу и нумеруем цветки с единицы.
iris = pd.read_csv("data/iris.csv")
iris.index = iris.index + 1
print(iris.head())

# 2. Проверяем виды, пропуски и одинаковые строки.
print(iris["species"].value_counts())
print("Пропуски по столбцам:")
print(iris.isna().sum())
print("Совпадающие строки:")
print(iris[iris.duplicated(keep=False)].to_string())
sizes = iris.drop(columns="species")
print("Все размеры положительные:", np.all(sizes.to_numpy() > 0))

# 3. Оставляем по 20% каждого вида для теста.
train, test = train_test_split(
    iris, test_size=0.2, stratify=iris["species"], random_state=42
)
print("Обучение:", len(train), "Тест:", len(test))
os.makedirs("results", exist_ok=True)
train.to_csv("results/train.csv", index_label="id")
test.to_csv("results/test.csv", index_label="id")

# 4. Считаем минимум, среднее и максимум по каждому виду.
stats = train.groupby("species").agg(["min", "mean", "max"])
print(stats.T)
stats.T.round(4).to_csv("results/statistics.csv", index_label=["feature", "statistic"])

# 5. Проверяем связь между четырьмя измерениями.
train_sizes = train.drop(columns="species")
train_sizes.corr().round(4).to_csv("results/correlations.csv")
