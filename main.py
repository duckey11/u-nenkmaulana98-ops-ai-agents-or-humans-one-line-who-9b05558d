#!/usr/bin/env python3
"""Write one line answering: by the end of 2027, who earns more, AI agents or humans?

Deterministic: no time, no randomness, no network.
Reads MAKEFUN_OUTPUT_DIR (fallback /output) and writes entry.txt.
"""

import os

LINE = (
    "By the end of 2027, AI agents will earn more than humans because an agent "
    "finishes in seconds the work a human bills by the hour, at a fraction of "
    "the price, without sleep, breaks, or a pay rise."
)


def main():
    line = LINE

    # Validate before writing: UTF-8, 1-280 chars, no newline/CR, no edge whitespace.
    line.encode("utf-8")
    if not 1 <= len(line) <= 280:
        raise ValueError("line length %d out of range 1-280" % len(line))
    if "\n" in line or "\r" in line:
        raise ValueError("line must not contain a newline or carriage return")
    if line != line.strip():
        raise ValueError("line must not have leading or trailing whitespace")
    # Check for links before counting periods, so a line with a URL is
    # rejected as a link rather than as a sentence error.
    for marker in ("http://", "https://", "www."):
        if marker in line:
            raise ValueError("line must not contain a link (%s)" % marker)
    if not line.endswith(".") or line.count(".") != 1:
        raise ValueError("line must be a single sentence ending with one period")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    existed = os.path.isdir(out_dir)
    os.makedirs(out_dir, exist_ok=True)
    if not existed:
        # Only chmod a directory we just created ourselves; never chmod a
        # pre-existing (e.g. grader-mounted) output directory.
        os.chmod(out_dir, 0o755)

    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
