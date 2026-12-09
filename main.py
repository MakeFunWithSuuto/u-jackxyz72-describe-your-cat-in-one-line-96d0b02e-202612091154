from pathlib import Path

LINE = "Pickle, one-eared grey tom, screams outside the bathroom at 4:10 a.m. until I run the tap, sniffs the water, walks off, and has never once been thirsty: he just needs me up to witness the exit."

out = Path("/output")
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE, encoding="utf-8")
