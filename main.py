"""What the Fridge Grumbles at 2 AM — sharpened entry for Mami (make.fun).

Writes one complaint line to entry.txt in the output directory
($MAKEFUN_OUTPUT_DIR, default /output). Python stdlib only.
"""

LINE = "2 a.m. again? You open me, stare like the leftovers owe you money, eat my cheese standing up, then leave my door open like I'm air-conditioning the kitchen."


import os


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
