from pathlib import Path

LINE = "Mayo thinly on sourdough outsides, sharp cheddar plus mozzarella and a whisper of mustard inside, griddle low 3 minutes a side under a lid, rest 1 minute, cut on the diagonal for the pull."

out_dir = Path("/output")
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(LINE.strip(), encoding="utf-8")
