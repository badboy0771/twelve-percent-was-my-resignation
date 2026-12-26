"""Twelve Percent Was My Resignation.

A phone battery does not always die at 12 percent. Sometimes it
hands in its notice. The owner looked at 20 percent and called it
"basically full", then spent night after night reviving the poor
thing with a frayed cable and false hope. Twelve percent was not
an empty tank; it was the last dignified moment to quit before
the flashlight, the maps, and one more video finished the job.

The joke works in one hit: resignation instead of death, the
owner's own optimism quoted back at them, and the frayed cable
every phone owner recognises. No charger was consulted.

Running this program writes that one line, exactly, to
/output/entry.txt as UTF-8. It uses only the standard library,
works offline, and writes the file directly (world-readable,
mode 0644) so any grader user can read it back.
"""

import os
import sys

ENTRY = (
    "I quit at 12%\u2014you called 20% 'basically full' and kept "
    "reviving me nightly with a frayed cable and false hope."
)
OUTPUT_PATH = "/output/entry.txt"
GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 140


def check_entry(text):
    """Hold the line to the competition gate before writing it.

    The gate is UTF-8 text of 1 to 140 characters, not only white
    space. The brief also wants one line, so a stray newline is
    treated as a defect here rather than shipped to the judge.
    The shipped line is 110 characters: comfortably inside the
    gate, long enough for the setup and the frayed-cable punch,
    short enough to land in a single breath when read aloud.
    """
    if not GATE_MIN_CHARS <= len(text) <= GATE_MAX_CHARS:
        raise ValueError("entry is outside the 1-140 character gate")
    if not text.strip():
        raise ValueError("entry is only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")  # must round-trip as UTF-8 for the gate
    return text


def write_entry(text):
    """Write the line where the grader looks, world-readable."""
    folder = os.path.dirname(OUTPUT_PATH)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(OUTPUT_PATH, 0o644)


def main():
    write_entry(check_entry(ENTRY))
    return 0


if __name__ == "__main__":
    sys.exit(main())
