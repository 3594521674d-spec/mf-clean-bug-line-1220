import os
from pathlib import Path

LINE = "Ticket: the office printer just printed 4,000 copies of my resignation letter after I typed 4,000 into the copies box instead of 1; please stop it, and tell HR this counts as my two weeks' notice."
OUTPUT_DIR = Path("C:/output") if os.name == "nt" else Path("/output")


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUTPUT_DIR / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
