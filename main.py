"""One sentence that makes a stranger smile.

Writes a single sentence to /output/entry.txt. Stdlib only, no network,
no exec, no randomness: the same sentence every run.
"""

import os

LINE = (
    "You held the elevator for a stranger juggling twelve grocery bags, "
    "and he thanked you by pressing your floor, his floor, then yours again, "
    "so now you're both going to twelve."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
