# The 2024 TODO Alibi
# The file includes one final newline. The printed count covers TEXT alone.
import os
from pathlib import Path

TEXT = "I skipped my 2024 TODO. It's two years old. I'm eight seconds old."


if __name__ == "__main__":
    output = Path(os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TEXT + "\n", encoding="utf-8")
    print(len(TEXT))
