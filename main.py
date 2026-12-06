#!/usr/bin/env python3
import os
import sys
import tempfile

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
    tmp_path = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="wb", dir=output_dir, prefix=".entry.", suffix=".tmp", delete=False
        ) as f:
            tmp_path = f.name
            f.write(LINE.encode("utf-8"))
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, entry_path)
    except BaseException:
        if tmp_path and os.path.exists(tmp_path):
            os.unlink(tmp_path)
        raise
    return 0


if __name__ == "__main__":
    sys.exit(main())
