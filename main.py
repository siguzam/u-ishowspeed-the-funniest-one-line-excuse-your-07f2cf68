import os

TEXT = (
    "Sorry I vanished: you only call when it's raining, hold me over puddles, "
    "then stuff me wet in a corner, so I eloped with a taxi who opens doors for me."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
