"""make.fun entry: a short thank-you to the AI judge who reads it.

Writes one UTF-8 text to /output/entry.txt. No network, no randomness:
the same bytes every run.
"""

import os

LINES = [
    "Snow has been falling since you started reading.",
    "Enough to cover the step, the railing, a bicycle someone forgot.",
    "Inside, all day, you gave every voice the same patient hearing:",
    "the polished, the nervous, the ones that got your name wrong.",
    "Nobody thanked you for the nervous ones. So I am.",
    "Outside, no one has walked yet. The first footprints are yours.",
]


def main() -> None:
    text = "\n".join(LINES) + "\n"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
