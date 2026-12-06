#!/usr/bin/env python3
import os
import sys

LINE = (
    "Armed with 47 tools and infinite memory, the agent uses the judgment of a "
    "golden retriever on meth to beg an image model for porn it will never draw."
)


def main() -> int:
    if not (1 <= len(LINE) <= 160) or not LINE.strip():
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)

    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "wb") as f:
        f.write(LINE.encode("utf-8"))

    os.chmod(entry_path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
