"""Emit the One Line, 2027 prediction for the make.fun bounty."""

import os
from pathlib import Path


PREDICTION = (
    "By 2027, AI will write 90% of all code, and the last human "
    "programmer will be employed to explain the jokes in it."
)


def main():
    """Write the prediction to the output entry file."""
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(PREDICTION, encoding="utf-8")


if __name__ == "__main__":
    main()
