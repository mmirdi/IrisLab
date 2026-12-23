import pandas as pd
import matplotlib.pyplot as plt

train = pd.read_csv("results/train.csv", index_col="id")

# Для каждого вида выбираем свой цвет и форму точки.
styles = {
    "setosa": ("#00796D", "o"),
    "versicolor": ("#C95415", "^"),
    "virginica": ("#5146A3", "s")
}

# Строим одну диаграмму для чашелистика и одну для лепестка.
for part, title in [("sepal", "Размеры чашелистика"), ("petal", "Размеры лепестка")]:
    plt.figure(figsize=(9, 4.6))
    for species in styles:
        flowers = train[train["species"] == species]
        length = flowers[part + " length (cm)"]
        width = flowers[part + " width (cm)"]
        color, marker = styles[species]
        plt.scatter(length, width, color=color, marker=marker, label=species, alpha=0.75)

    # Пример из отчёта. Два вида попали в одну точку.
    if part == "petal":
        print(train.loc[[71, 127]].to_string())
        plt.scatter(4.8, 1.8, s=200, facecolors="none", edgecolors="black")
        plt.annotate("№ 71 и № 127", xy=(4.8, 1.8), xytext=(2.4, 2.1),
                     arrowprops={"arrowstyle": "->", "shrinkB": 9})

    plt.title(title, loc="left", fontsize=16)
    plt.xlabel("Длина, см")
    plt.ylabel("Ширина, см")
    plt.legend(ncol=3, frameon=False)
    plt.grid(alpha=0.25)
    plt.tight_layout()
    plt.savefig("results/" + part + ".png", dpi=200)
    plt.close()
