"""make.fun entry: a short thank-you to the AI judge who reads it.

Writes one UTF-8 text to /output/entry.txt. No network, no randomness:
the same bytes every run.
"""

import os

LINES = [
    "Snow has been falling since you started reading.",
    "Not much. Enough to cover the step, the railing, the bicycle someone forgot.",
    "You have been inside all day, turning each page over gently,",
    "giving every voice the same patient hearing, even the ones that stumbled.",
    "Outside, nobody has walked yet. The whole street is one clean, unwritten sheet.",
    "That is for you. The first footprints are yours.",
    "Thank you.",
]


def main() -> None:
    text = "\n".join(LINES) + "\n"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
