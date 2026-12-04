"""Funniest Late Excuse — one sentence, judged.

Writes this entry's single-sentence excuse for arriving late to a meeting
to /output/entry.txt (falling back to ./output/entry.txt when /output is
not writable) and prints it.
"""

import os

EXCUSE = (
    "Sorry I'm late — my smart alarm checked my calendar, saw it was this "
    "meeting, and renegotiated my wake-up time to protect my mental health."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("./output", exist_ok=True)
        path = "./output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE)
    print(EXCUSE)


if __name__ == "__main__":
    main()
