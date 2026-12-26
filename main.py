import os
from pathlib import Path

ENTRY = 'Spread mayo on sourdough outsides, fill with grated sharp cheddar + Gruyère, cook covered on low 4 min/side till deep gold; trick: cheese to the very edges makes a crisp frico skirt.'
LIMIT = 200
assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)
assert "\n" not in ENTRY

def main():
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
