#!/usr/bin/env python3
"""One panicked text to the boss, written to entry.txt.

The joke is the detail, not the apology: two hours late, hand soap
on the toothbrush, and a sprint that tastes of lavender. This
program simply stamps that single message into the output folder
the harness points it at, every run byte-for-byte the same.
"""

import os
import stat

# Three beats carry the whole entry: the apology, the hand-soap
# disaster, and the lavender punchline nobody at work will forget.
APOLOGY = "Boss, I'm so sorry, just woke up two hours late, panicked, "
DISASTER = "brushed my teeth with hand soap. Sprinting in now. "
PUNCHLINE = "I taste like lavender."
MESSAGE = APOLOGY + DISASTER + PUNCHLINE

MAX_CHARS = 180  # the gate refuses anything longer than this
MAX_WORDS = 25  # the brief caps the excuse at twenty-five words


def check_message(message):
    """Refuse to ship a text that would fail the gate or the brief."""
    if not 1 <= len(message) <= MAX_CHARS:
        raise ValueError("message length out of range: %d" % len(message))
    if len(message.split()) > MAX_WORDS:
        raise ValueError("message has too many words")
    if "\n" in message or not message.strip():
        raise ValueError("message must be one non-blank line")
    return message


def pick_output_folder():
    """Prefer the harness folder; fall back to a local one for testing."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(folder, exist_ok=True)
        probe = os.path.join(folder, ".write-probe")
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("ok")
        os.remove(probe)
        return folder
    except OSError:
        fallback = os.path.join(os.getcwd(), "output")
        os.makedirs(fallback, exist_ok=True)
        return fallback


def stamp_message(folder, message):
    """Write the message as entry.txt with plain readable permissions."""
    destination = os.path.join(folder, "entry.txt")
    with open(destination, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(message)
    readable = stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH
    os.chmod(destination, readable)
    return destination


def main():
    message = check_message(MESSAGE)
    written_to = stamp_message(pick_output_folder(), message)
    print(written_to)
    print(len(message))


if __name__ == "__main__":
    main()
