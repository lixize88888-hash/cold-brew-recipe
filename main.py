import os
from pathlib import Path

# Barista cold brew concentrate formula (kept under the 180-char limit).
FORMULA = (
    "60g coarse coffee + 500g cold water in a jar; steep 16h, filter twice. "
    "Dilute 1:2 over ice. Secret: wet grounds first, never squeeze the filter."
)


def write_entry() -> Path:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(FORMULA, encoding="utf-8")
    return target


def main() -> None:
    print(f"Wrote {write_entry()}")


if __name__ == "__main__":
    main()
