"""A very grumpy fridge finally speaks up at two in the morning."""

import os

LINE = "It's 2 a.m., you flung me open, stared like I owed you rent, ate cheese standing in my light, and left my door hanging wide — close me or marry me, pick one."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
