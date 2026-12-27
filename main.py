from pathlib import Path

method = "Butter sourdough on the outside, layer sharp cheddar with a little mozzarella, griddle low and slow till deep gold on both sides, rest one minute, then pull apart slowly."
Path("/output").mkdir(parents=True, exist_ok=True)
Path("/output/entry.txt").write_text(method.strip() + "\n")
