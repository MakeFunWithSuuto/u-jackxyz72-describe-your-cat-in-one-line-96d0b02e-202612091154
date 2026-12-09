from pathlib import Path

LINE = "Pickle, one-eared grey tom, screams at the bathroom door at 4:10 a.m. until I run the tap, sniffs it once, and leaves; I'm left barefoot in the dark, sink running, his full water bowl untouched."

out = Path("/output")
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE, encoding="utf-8")
