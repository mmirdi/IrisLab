import pandas as pd
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import confusion_matrix

# Обучаем выбранную модель на 120 цветках.
train = pd.read_csv("results/train.csv", index_col="id")
test = pd.read_csv("results/test.csv", index_col="id")
model = KNeighborsClassifier(n_neighbors=5)
model.fit(train.drop(columns="species"), train["species"])

# В модель передаём только четыре измерения.
X = test.drop(columns="species")
y = test["species"]
prediction = model.predict(X)
print("Верных ответов:", sum(y == prediction), "из", len(test))
print("Точность:", round(model.score(X, y) * 100, 2), "%")

# Строки — настоящие виды, столбцы — прогнозы.
matrix = confusion_matrix(y, prediction, labels=model.classes_)
table = pd.DataFrame(matrix, index=model.classes_, columns=model.classes_)
print(table)
table.to_csv("results/confusion.csv")

# Номера соседей помогут объяснить каждый прогноз.
indices = model.kneighbors(X, return_distance=False)
answers = pd.DataFrame({"species": y, "prediction": prediction})
for i in range(5):
    answers[f"neighbor_{i+1}"] = train.index[indices[:, i]]
print("Ошибок:", sum(y != prediction))
answers.sort_index().to_csv("results/predictions.csv")
