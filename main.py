# The 2024 TODO Alibi
import os
from pathlib import Path

TEXT = "I assigned my 2024 TODO to a coworker I hallucinated."


if __name__ == "__main__":
    output = Path(os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TEXT + "\n", encoding="utf-8")
    print(len(TEXT))
