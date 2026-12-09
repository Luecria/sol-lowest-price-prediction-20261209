"""Validate a SOL price prediction and write it as a single output line."""

import os
from pathlib import Path
import re


CALL = "SOL low: $57.42 — BTC’s 17% relief rebound should hold, but SOL may undercut $58.68; invalid below $56.80."


def validate_call(call):
    if not call:
        raise ValueError("Call must not be empty")
    if len(call.splitlines()) != 1 or "\n" in call or "\r" in call:
        raise ValueError("Call must contain exactly one line")
    if len(call) > 180:
        raise ValueError("Call must not exceed 180 characters")
    if not re.search(r"\$\d+\.\d{2}", call):
        raise ValueError("Call must contain a dollar price to the cent")


def main():
    validate_call(CALL)

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(CALL, encoding="utf-8")
    print(f"{CALL} ({len(CALL)} characters)")


if __name__ == "__main__":
    main()
