import os
from pathlib import Path

LINE = "I added a 400-line config to print Hello World because greeting the entire planet felt like it needed legal approval and a rollback plan."

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
