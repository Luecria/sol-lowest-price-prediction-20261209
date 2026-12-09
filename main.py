import os
from pathlib import Path
import re


CALL = "SOL low: $57.42 — BTC’s 17% relief rebound should hold, but SOL may undercut $58.68; invalid below $56.80."


def main():
    if not CALL or "\n" in CALL or "\r" in CALL or not 1 <= len(CALL) <= 180:
        raise ValueError("Call must be one line of 1 to 180 characters")
    if not re.search(r"\$\d+\.\d{2}", CALL):
        raise ValueError("Call must contain a dollar price to the cent")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(CALL, encoding="utf-8")
    print(f"{CALL} ({len(CALL)} characters)")


if __name__ == "__main__":
    main()
