from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

root = Path(__file__).resolve().parents[1]
dist = root / "dist"
dist.mkdir(exist_ok=True)

with ZipFile(dist / "function.zip", "w", ZIP_DEFLATED) as archivo:
    archivo.write(root / "lambda" / "app.py", "app.py")

print("dist/function.zip")