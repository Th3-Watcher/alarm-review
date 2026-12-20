"""Entry: one comedy line, make.fun competition entry."""
import os
from pathlib import Path
LINE = """One star. Woke me up. Would not recommend to anyone who enjoys sleep, peace, or pressing snooze nine times in a row."""
out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE, encoding="utf-8")
