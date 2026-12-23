"""Собираем страницу с данными и иллюстрацией для работы без интернета."""
import base64
from pathlib import Path
import pandas as pd

folder = Path(__file__).resolve().parent
data = ""
for name in ["train", "test"]:
    df = pd.read_csv(folder / "results" / (name + ".csv"))
    data += "const " + name + " = " + df.to_json(orient="values") + ";\n"

image = base64.b64encode((folder / "iris.png").read_bytes()).decode()
page = (folder / "template.txt").read_text(encoding="utf-8")
page = page.replace('src="iris.png"', 'src="data:image/png;base64,' + image + '"')
script = (folder / "app.js").read_text(encoding="utf-8")
page = page.replace('<script src="data.js"></script>', "<script>" + data + "</script>")
page = page.replace('<script src="app.js"></script>', "<script>" + script + "</script>")
(folder / "IrisLab.html").write_text(page, encoding="utf-8")
