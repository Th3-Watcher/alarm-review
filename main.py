"""make.fun text-judge entry: the funniest one-line alarm clock review.

Sandbox contract: `python3 -P -s /bot/main.py`, 60s wall, no network, user
65534, TZ=UTC. The whole job: place one comedy review line into
/output/entry.txt where the judge model can read it. No stdin, no args.
"""
import os
from pathlib import Path

# One line, <= 140 chars: a review blurb sharp enough to print on the snooze
# button itself - star rating up front, then the escalating "flaws".
LINE = (
    "One star. Woke me up. Would not recommend to anyone who enjoys sleep, "
    "peace, or pressing snooze nine times in a row."
)

# Grader mounts a writable /output; local tests override via MAKEFUN_OUTPUT_DIR.
OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

entry = OUTPUT_DIR / "entry.txt"
entry.write_text(LINE, encoding="utf-8")
entry.chmod(0o644)  # /output files must stay readable by sandbox user 65534
