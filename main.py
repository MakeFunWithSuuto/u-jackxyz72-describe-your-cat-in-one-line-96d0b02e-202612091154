from pathlib import Path

LINE = "Pickle, one-eared grey tom, screams outside the bathroom at 4:10 a.m. until I run the tap, sniffs the water once, walks off, and leaves me barefoot in the dark with the sink running."

out = Path("/output")
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE, encoding="utf-8")
