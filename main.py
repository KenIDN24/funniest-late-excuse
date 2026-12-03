"""Funniest Late Excuse: One Sentence, Judged.

Writes a single-sentence late excuse to /output/entry.txt.
Gate (RULES.txt): UTF-8 text, 1 to 199 characters, not only whitespace.
The line is a fixed, panel-chosen entry; the program just emits it.
"""
import os
import sys

ENTRY = (
    "A pigeon in a hard hat supervised the crosswalk and I couldn't "
    "legally proceed until it finished its clipboard checklist."
)

# Judge criteria (RULES.txt, most important first): absurd cause, tight
# one-sentence landing with a twist at the end, fresh (no stock traffic /
# alarm / oversleeping), concrete detail, natural spoken rhythm.
# The line targets all five: a hard-hat pigeon with a clipboard checklist
# is an absurd, specific, spoken excuse that pays off at the final word.
GATE_MIN = 1
GATE_MAX = 199


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY
    if not (GATE_MIN <= len(text) <= GATE_MAX):
        raise SystemExit("entry fails gate length")
    if text.count(".") != 1:
        raise SystemExit("entry must be exactly one sentence")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    # Read-back self-check: the file on disk must be the entry, nothing else.
    with open(path, encoding="utf-8") as fh:
        if fh.read() != text + "\n":
            raise SystemExit("entry.txt read-back mismatch")
    return 0


if __name__ == "__main__":
    sys.exit(main())
