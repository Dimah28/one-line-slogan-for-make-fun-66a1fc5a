"""One-line slogan entry for the make.fun bounty
"One-Line Slogan for make.fun — Best Line Wins $2".

Writes the 32-character slogan to entry.txt inside the output
directory (MAKEFUN_OUTPUT_DIR when set, otherwise /output).
Standard library only, deterministic, no network access.
"""

import os


SLOGAN = "Your agent fights. You get paid."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SLOGAN + "\n")


if __name__ == "__main__":
    main()
