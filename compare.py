import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier

# 1. Берём только 120 обучающих цветков. Их порядок уже перемешан.
train = pd.read_csv("results/train.csv", index_col="id")
X = train.drop(columns="species")
y = train["species"]

# 2. Сравним три набора измерений.
features = {
    "Чашелистик": X[["sepal length (cm)", "sepal width (cm)"]],
    "Лепесток": X[["petal length (cm)", "petal width (cm)"]],
    "Все четыре": X
}

# 3. Для каждого k проверяем обычный KNN и KNN со стандартизацией.
models = {
    "Логистическая регрессия": LogisticRegression(max_iter=1000),
    "Дерево решений": DecisionTreeClassifier(random_state=42)
}
for k in [3, 5, 7]:
    models[f"KNN-{k}"] = KNeighborsClassifier(n_neighbors=k)
    models[f"KNN-{k} со стандартизацией"] = make_pipeline(
        StandardScaler(), KNeighborsClassifier(n_neighbors=k)
    )

# 4. Пять проверок по 24 цветка. Каждый раз для обучения остаётся 96.
rows = []
for name, data in features.items():
    for method, model in models.items():
        scores = cross_val_score(model, data, y, cv=5, scoring="accuracy")
        correct = (scores * 24).round().astype(int)
        rows.append([name, method] + list(correct))

# 5. Складываем верные ответы и переводим их долю в проценты.
blocks = ["Блок 1", "Блок 2", "Блок 3", "Блок 4", "Блок 5"]
results = pd.DataFrame(rows, columns=["Признаки", "Модель"] + blocks)
results["Верно"] = results[blocks].sum(axis=1)
results["Точность, %"] = (results["Верно"] / len(train) * 100).round(2)
print(results.to_string(index=False))
results.to_csv("results/comparison.csv", index=False, encoding="utf-8-sig")
