import os

TEXT = "Mayo thinly on sourdough outsides, sharp cheddar plus mozzarella and a whisper of mustard inside, griddle low 3 minutes a side under a lid, rest 1 minute, cut on the diagonal for the pull."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT.strip())
