# The 2024 TODO Alibi — the printed count excludes the trailing newline.
import os
from pathlib import Path

TEXT = "I left my 2024 TODO for a smarter model. So did it."


if __name__ == "__main__":
    output = Path(os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TEXT + "\n", encoding="utf-8")
    print(len(TEXT))
