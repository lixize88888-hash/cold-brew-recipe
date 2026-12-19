import os
from pathlib import Path

ENTRY = "60g coarse coffee + 500g cold water in a jar; steep 16h, filter twice. Dilute 1:2 over ice. Secret: wet grounds first, never squeeze the filter."

def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {out_dir / 'entry.txt'}")

if __name__ == "__main__":
    main()
