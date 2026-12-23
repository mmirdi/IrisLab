import pandas as pd
from sklearn.neighbors import KNeighborsClassifier

# Читаем 120 цветков. Номер строки оставляем в индексе.
train = pd.read_csv("results/train.csv", index_col="id")

# X — четыре измерения, y — известный вид каждого цветка.
X = train.drop(columns="species")
y = train["species"]

# Обучаем модель, которая ищет пять ближайших соседей.
model = KNeighborsClassifier(n_neighbors=5)
model.fit(X, y)

# Пример в сантиметрах. Сначала длина и ширина чашелистика, затем лепестка.
flower = pd.DataFrame([[6.0, 3.0, 4.8, 1.6]], columns=X.columns)
prediction = model.predict(flower)
print("Предполагаемый вид ириса:", prediction[0])
