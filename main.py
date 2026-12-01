"""Hand the sealed one-line entry to the grader's output folder."""

import os
from pathlib import Path


def deliver():
    folder = Path(__file__).resolve().parent
    payload = (folder / "entry.txt").read_bytes()
    destination_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    destination_dir.mkdir(parents=True, exist_ok=True)
    target = destination_dir / "entry.txt"
    with target.open("wb") as stream:
        stream.write(payload)
    os.chmod(target, 0o644)


if __name__ == "__main__":
    deliver()
