from pathlib import Path

shatter_crisp_line = "Butter the outsides of thick sourdough, stack sharp cheddar, mozzarella and a whisper of mustard, press in a cold pan on low until both sides shatter-crisp, rest one minute, then pull apart slowly."
shatter_crisp_path = Path("/output/entry.txt")
shatter_crisp_path.parent.mkdir(parents=True, exist_ok=True)
shatter_crisp_path.write_text(shatter_crisp_line.strip())
