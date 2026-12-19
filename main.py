import os
from pathlib import Path

ENTRY = (
    "120g coffee, raw-sugar coarse grind +600g cold water in jar; "
    "stir, steep 14h covered. Paper-filter, chill, "
    "dilute 1:2 water/milk. Secret: don't squeeze grounds—"
    "bitterness stays."
)


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
