import os
from pathlib import Path

LINE = "I added a 400-line config to print Hello World because greeting the entire planet felt like it needed legal approval and a rollback plan."

# The entry must stay a single short line; fail loudly rather than
# silently writing something that breaks that contract.
MAX_LINE_CHARS = 200

if "\n" in LINE or "\r" in LINE:
    raise ValueError("LINE must be a single line")
if len(LINE) > MAX_LINE_CHARS:
    raise ValueError(f"LINE is {len(LINE)} chars, over the {MAX_LINE_CHARS}-char limit")

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
