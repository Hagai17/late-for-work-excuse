"""Late-for-work excuse entry.

Writes the single winning excuse line to /output/entry.txt.

The line was picked by duelling 12 drafts against 6 proxy rival archetypes
in both orders (see duels.md in the build workspace): the film-crew line won
0.90 / 0.90, the best of any draft. It is exactly 120 characters, the gate
cap, so it is written with no trailing newline and validated here before
writing — if the text ever drifts out of the 1-120 character gate, the
program fails loudly instead of submitting an invalid entry.
"""

import os

LINE = "Sorry I'm late - a film crew closed my street to shoot a scene about a man late for work, and I got cast as the traffic."

OUTPUT_PATH = "/output/entry.txt"


def main():
    text = LINE
    if not 1 <= len(text) <= 120:
        raise ValueError(f"entry is {len(text)} characters, gate needs 1-120")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
