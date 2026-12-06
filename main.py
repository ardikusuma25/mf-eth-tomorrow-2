# ETH Tomorrow (make.fun)
# Gate: /output/entry.txt is UTF-8 text within the contest limit.
# The call is the program's whole text; main.py writes it.

import os

ENTRY = 'ETH closes tomorrow at $1,385. It knocked on $1,424 today and was turned away within the hour, and a market refused at the same ceiling twice seldom breaks it on the third try without fresh buyers - volume only thinned as price rose. Invalidation: a daily close above $1,425.'


def write_entry(text, out_dir="/output"):
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


def main():
    write_entry(ENTRY)
    print(f"wrote entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
