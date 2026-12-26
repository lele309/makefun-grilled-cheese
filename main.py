import os

TEXT = "Spread mayo thinly on sourdough outsides, layer sharp cheddar with a little mozzarella and a smear of mustard, griddle low 3 minutes a side under a lid, rest 1 minute before cutting."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT.strip())
