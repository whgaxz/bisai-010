import os
from pathlib import Path

TEXT = "It's me, your balance: you just spent $86 on a 'self-watering' plant at 2 a.m. I watered your savings down to $4.09. Sleep tight."


def main() -> None:
    text = TEXT.strip()
    assert 1 <= len(text) <= 179, f"entry length out of range: {len(text)}"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
