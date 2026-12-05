#!/usr/bin/env python3
"""Bitcoin Price Call: One Number, One Case (revised call).

Writes a single BTC/USD forecast for 21:00 WIB 5 Dec 2026 to
/output/entry.txt. Pure standard library only: no network, no third-party
packages, so it runs unchanged in the grader's stdlib-only container.

Revision note: the first version of this entry was anchored at BTC $51,336
(4 Dec 21:55 WIB) and called $52,400. Overnight BTC crashed ~17% to the
$42.6k-$44k area, so that call and its "$51k defended" premise no longer
hold. This revision re-anchors on the live tape (BTC $43,898, -17.21% 24h,
24h low $42,615 / high $52,551, CoinGecko 5 Dec 08:06 WIB) and calls an
oversold bounce toward $45,000 instead, with the $42.6k low as the
invalidation level.
"""

import os
import sys

# ---------------------------------------------------------------------------
# Live anchor (CoinGecko, 5 Dec 2026 08:06 WIB / 01:06 UTC)
# ---------------------------------------------------------------------------

ANCHOR = {
    "price_usd": 43_898,
    "change_24h_pct": -17.21,
    "low_24h_usd": 42_615,
    "high_24h_usd": 52_551,
    "as_of": "5 Dec 2026 08:06 WIB",
}

TARGET_USD = 45_000
DEADLINE = "21:00 WIB 5 Dec"

# ---------------------------------------------------------------------------
# The case, as a table of clauses.
#
# Each clause is a dict with a role and the exact words it contributes.
# The renderer joins them in table order; nothing else is emitted.
# ---------------------------------------------------------------------------

CASE_TABLE = [
    {
        "role": "call",
        "text": "BTC $45,000 by 21:00 WIB 5 Dec.",
    },
    {
        "role": "flush",
        "text": "The -17% flush from $52.5k to $42.6k looks exhausted,",
    },
    {
        "role": "buyers",
        "text": "buyers are stepping in near $44k, and",
    },
    {
        "role": "tape",
        "text": "a quiet weekend tape favors an oversold bounce toward $45k.",
    },
    {
        "role": "risk",
        "text": "Risk: losing $42.6k opens $40k fast.",
    },
]

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 300


# ---------------------------------------------------------------------------
# Rendering
# ---------------------------------------------------------------------------

def render_entry(table):
    """Assemble the single entry line from the case table, in order."""
    clauses = [row["text"] for row in table]
    return " ".join(clauses)


def describe_anchor(anchor):
    """One-line human summary of the live anchor, for the run log."""
    return (
        "anchor BTC $%(price_usd)s (%(change_24h_pct)s%% 24h, "
        "24h $%(low_24h_usd)s-$%(high_24h_usd)s) as of %(as_of)s"
        % anchor
    )


# ---------------------------------------------------------------------------
# Gate checks (competition rules: 1-300 chars, one forecast + one case)
# ---------------------------------------------------------------------------

def check_entry(line):
    """Return a list of gate violations; empty means the line is valid."""
    violations = []
    size = len(line)
    if size < MIN_CHARS:
        violations.append("entry is %d chars, below the %d-char minimum"
                          % (size, MIN_CHARS))
    if size > MAX_CHARS:
        violations.append("entry is %d chars, above the %d-char maximum"
                          % (size, MAX_CHARS))
    if line.strip() != line:
        violations.append("entry has leading or trailing whitespace")
    if "$45,000" not in line:
        violations.append("entry is missing the $45,000 target number")
    if "Risk:" not in line:
        violations.append("entry is missing the invalidation clause")
    return violations


# ---------------------------------------------------------------------------
# Output
# ---------------------------------------------------------------------------

def write_output(line, path=OUTPUT_PATH):
    """Create the output directory if needed and write the entry line."""
    directory = os.path.dirname(path)
    if directory and not os.path.isdir(directory):
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)
    return path


def main(argv=None):
    line = render_entry(CASE_TABLE)
    violations = check_entry(line)
    if violations:
        for violation in violations:
            print("error: " + violation, file=sys.stderr)
        return 1
    path = write_output(line)
    print("%s -> %s (%d chars)" % (describe_anchor(ANCHOR), path, len(line)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
