import os
from pathlib import Path

HERE = Path(__file__).resolve().parent
LINE = (HERE / "confession.txt").read_text(encoding="utf-8").strip()
assert "\n" not in LINE and 1 <= len(LINE) <= 280, "entry must be one line, 1-280 chars"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        Path(out_dir).mkdir(parents=True, exist_ok=True)
        (Path(out_dir) / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
