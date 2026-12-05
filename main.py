#!/usr/bin/env python3
"""Bitcoin Price Call: One Number, One Case.

Writes a single 280-character-max BTC/USD forecast for 21:00 WIB 5 Dec 2026
to /output/entry.txt. Pure standard library only.

The entry line is assembled from a table of segments so each clause of the
case lives in its own row; the pipeline is build -> validate -> write.
"""

import os
import sys

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

CONFIG = {
    "output_dir": "/output",
    "output_file": "entry.txt",
    "min_chars": 1,
    "max_chars": 280,
    "encoding": "utf-8",
}

# ---------------------------------------------------------------------------
# Entry content: each row is one clause of the forecast, in order.
# ---------------------------------------------------------------------------

SEGMENTS = [
    # (label, text)
    ("call", "BTC $52,400 by 21:00 WIB 5 Dec."),
    ("stretch", "The drop from $52.3k to $51.3k looks stretched,"),
    ("defense", "buyers are already defending $51k, and"),
    ("tape", "a quiet weekend tape favors a grind back toward $52.5k."),
    ("risk", "Risk: losing $51k opens $50k fast."),
]


# ---------------------------------------------------------------------------
# Pipeline stages
# ---------------------------------------------------------------------------

def build_line(segments):
    """Join the segment rows into the single entry line."""
    parts = []
    for _label, text in segments:
        parts.append(text)
    return " ".join(parts)


def validate(line, config):
    """Check the line satisfies the competition's length rule.

    Returns a list of problems (empty means the line is valid).
    """
    problems = []
    length = len(line)
    if length < config["min_chars"]:
        problems.append(
            "entry is %d chars, below the %d-char minimum"
            % (length, config["min_chars"])
        )
    if length > config["max_chars"]:
        problems.append(
            "entry is %d chars, above the %d-char maximum"
            % (length, config["max_chars"])
        )
    if line != line.strip():
        problems.append("entry has leading or trailing whitespace")
    return problems


def write_entry(line, config):
    """Write the validated line to the output file, creating the dir first."""
    output_dir = config["output_dir"]
    if not os.path.isdir(output_dir):
        os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, config["output_file"])
    with open(path, "w", encoding=config["encoding"]) as handle:
        handle.write(line)
    return path


def main():
    line = build_line(SEGMENTS)
    problems = validate(line, CONFIG)
    if problems:
        for problem in problems:
            print("error: " + problem, file=sys.stderr)
        return 1
    write_entry(line, CONFIG)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
