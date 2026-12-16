import os

TEXT = "It's me, your balance: you just spent $86 on a 'self-watering' plant at 2 a.m. I watered your savings down to $4.09. Sleep tight."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
