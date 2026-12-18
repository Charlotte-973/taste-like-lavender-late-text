#!/usr/bin/env python3
"""Write one late-for-work text message (24 words) to entry.txt.

Stdlib only, deterministic, no network. The output directory is
$MAKEFUN_OUTPUT_DIR when set, otherwise /output; when that directory
is not writable (local testing), it falls back to ./output.
"""

import os
import stat

ENTRY = (
    "Boss, I'm so sorry, just woke up two hours late, panicked, "
    "brushed my teeth with hand soap. Sprinting in now. I taste like lavender."
)


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 180, len(text)
    assert len(text.split()) <= 25, len(text.split())
    assert "\n" not in text
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        if not os.access(out_dir, os.W_OK):
            raise PermissionError(out_dir)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)  # 0644
    print(path)
    print(len(text))


if __name__ == "__main__":
    main()
