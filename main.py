from pathlib import Path

LINE = "Pickle, one-eared grey tom, screams at the bathroom door at 4:10 a.m. until I run the tap, sniffs it once, and leaves me barefoot in the dark, tap running, beside the full bowl he has never touched."

out = Path("/output")
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE, encoding="utf-8")
