from pathlib import Path

folder = Path("practice")

for item in folder.iterdir():
    print(item.name)
    