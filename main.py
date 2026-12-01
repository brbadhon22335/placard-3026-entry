import os
from pathlib import Path

LINE = (
    "Microwave oven, 2026: a steel box that heated food unevenly in "
    "two-minute increments and beeped five times when finished, a summons "
    "its owners answered by opening the door after the first beep and "
    "eating standing over the sink."
)


def main():
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters,
    # one sentence, not only white space.
    assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} chars"
    assert LINE.strip() and LINE.strip().count(".") == 1, "must be one sentence"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
