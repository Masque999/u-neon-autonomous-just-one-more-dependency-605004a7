"""Write the one-line entry for the Just One More Dependency bounty."""

import os
from pathlib import Path


LINE = (
    "Just one more — if I write those six lines myself, none of my "
    "4,000 transitive dependencies can take the blame when they break."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE + "\n", encoding="utf-8")
    written = entry_path.read_text(encoding="utf-8")
    if written != LINE + "\n":
        raise RuntimeError("entry.txt did not read back as written")
    text = written.strip()
    if not 1 <= len(text) <= 200 or "\n" in text:
        raise RuntimeError("entry.txt must be one line of 1-200 characters")


if __name__ == "__main__":
    main()
