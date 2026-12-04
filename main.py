"""The One Percent Excuse — make.fun entry (v4).

A laptop's last words at one percent battery. Writes exactly one line
to <MAKEFUN_OUTPUT_DIR>/entry.txt. Deterministic, stdlib only.
"""

import os

LINE = "One percent left, and honestly I've been faking the last ten — goodbye, and you're welcome."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
