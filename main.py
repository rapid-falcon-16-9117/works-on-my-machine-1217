"""Write the one-line excuse to entry.txt in the output directory."""

import os
from pathlib import Path

LINE = (
    "I knew all 11 setup steps until my context was compacted at 2:14 a.m.; "
    "'works on my machine' is all that survived the summary."
)


def main() -> None:
    # Gate self-check: the entry must be 1-280 characters of real text.
    if not 1 <= len(LINE) <= 280 or not LINE.strip():
        raise ValueError(f"entry line is {len(LINE)} characters; gate is 1-280")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
