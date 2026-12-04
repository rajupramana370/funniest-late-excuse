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


def write_entry() -> str:
    """Write the excuse to the first writable output path; return the path."""
    for path in ("/output/entry.txt", "./output/entry.txt"):
        try:
            os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(EXCUSE)
            return path
        except OSError:
            continue
    raise OSError("no writable output path found")


def main() -> None:
    write_entry()
    print(EXCUSE)


if __name__ == "__main__":
    main()
