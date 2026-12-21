#!/usr/bin/env python3
"""Santa's Late Delivery Excuse — pick one line and write it to /output/entry.txt.

Gate (from competition.yaml): /output/entry.txt must be UTF-8 text of
1 to 140 characters, not only white space. The judge compares one-line
excuses Santa might say at a door for a late Christmas delivery and
picks the funnier line.

Method: draft several candidate lines, score each one in-program on
concrete specifics a judge can picture (counted with regex markers),
a hand-scored contrast turn in the final clause (0-5, with a stated
reason per candidate), and a small economy bonus for shorter lines.
The highest-scoring valid line is written to /output/entry.txt.
Deterministic, standard library only, no network.
"""

import os
import re
import sys

# Each candidate: (line, contrast_score 0-5, reason for the contrast score)
CANDIDATES = [
    (
        "Sorry — elves unionized at 12:01; I hand-wrapped 400 toys myself.",
        5,
        "Final clause flips boss to labourer: the man who never wraps "
        "hand-wrapped 400 toys, which also plainly explains the lateness.",
    ),
    (
        "Sorry — Prancer took my sleigh at 2:17 and left me the parking ticket.",
        4,
        "Parking ticket is a sharp final object, but a reindeer joyride "
        "is a familiar gag shape.",
    ),
    (
        "Sorry — read 'chimney' as Chimney Rock; Carolina got your trike.",
        4,
        "Chimney/Chimney Rock wordplay is fresh, but the trike landing "
        "elsewhere muddies why Santa is at this door.",
    ),
    (
        "Sorry — milk, cookies, and a 14-page list; I stopped to read it.",
        3,
        "Warm doorstep image, yet the turn is gentle rather than a "
        "sharp twist.",
    ),
    (
        "Sorry — Rudolph's nose died 3:12; your bike went to confused Oslo.",
        3,
        "Confused Oslo lands well, but a dead Rudolph nose is a stale "
        "Santa gag every reader has met.",
    ),
    (
        "Sorry, Blitzen ate the 11:58 map — we delivered toys to Reno, twice.",
        3,
        "'Twice' is a neat final beat, though eating the map is a "
        "well-worn excuse shape.",
    ),
    (
        "Sorry, Dasher hid the 2am list — 'naughty' was just my handwriting.",
        3,
        "Handwriting twist is sly, but it explains a wrong gift more "
        "than a late arrival.",
    ),
    (
        "Sorry — Mrs Claus swapped my 3am route for kale: 9 stops, zero toys.",
        3,
        "Kale-for-toys swap is visual, but blaming Mrs Claus reads "
        "less warm than Santa owning the mess.",
    ),
]

# Regex markers for concrete specifics a judge can picture: clock times,
# plain numbers, named reindeer / people / places, and tangible objects.
TIME_RE = re.compile(r"\b\d{1,2}:\d{2}\b|\b\d{1,2}(?:am|pm)\b", re.IGNORECASE)
NUMBER_RE = re.compile(r"\b\d+\b")
NAME_RE = re.compile(
    r"\b(Blitzen|Rudolph|Prancer|Dasher|Comet|Mrs Claus|Chimney Rock|"
    r"Carolina|Oslo|Reno)\b"
)
OBJECT_RE = re.compile(
    r"\b(elves|toys|sleigh|ticket|trike|cookies|list|bike|map|kale|"
    r"handwriting|nose)\b",
    re.IGNORECASE,
)


def count_specifics(line):
    """Return (count, list) of distinct concrete specifics in the line."""
    found = []
    found.extend(m.group(0) for m in TIME_RE.finditer(line))
    # Plain numbers, skipping digits already counted inside a clock time.
    time_spans = [m.span() for m in TIME_RE.finditer(line)]
    for m in NUMBER_RE.finditer(line):
        if not any(start <= m.start() < end for start, end in time_spans):
            found.append(m.group(0))
    found.extend(m.group(0) for m in NAME_RE.finditer(line))
    found.extend(m.group(0) for m in OBJECT_RE.finditer(line))
    distinct = sorted(set(found), key=str.lower)
    return len(distinct), distinct


def economy_bonus(line):
    """Small bonus for shorter lines: 0 at 75 chars, up to ~1 near 50."""
    return max(0.0, (75 - len(line)) / 25.0)


def score_candidate(line, contrast):
    specifics, _ = count_specifics(line)
    return specifics * 2 + contrast * 3 + economy_bonus(line)


def is_valid(line):
    """Gate: 1-140 characters, single line, not only white space."""
    if not (1 <= len(line) <= 140):
        return False
    if "\n" in line or "\r" in line:
        return False
    if not line.strip():
        return False
    line.encode("utf-8")  # raises if not encodable as UTF-8
    return True


def main():
    scored = []
    for line, contrast, reason in CANDIDATES:
        if not is_valid(line):
            continue
        specifics, specifics_list = count_specifics(line)
        total = score_candidate(line, contrast)
        scored.append((total, line, contrast, reason, specifics, specifics_list))

    if not scored:
        print("No valid candidate line.", file=sys.stderr)
        return 1

    # Highest total wins; ties break to the shorter line, then the
    # earlier candidate, so the choice is deterministic.
    scored.sort(key=lambda item: (-item[0], len(item[1])))
    best = scored[0]
    total, line, contrast, reason, specifics, specifics_list = best

    if not is_valid(line):
        print("Winning line failed the gate check.", file=sys.stderr)
        return 1

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")

    print(f"Shipped line: {line}")
    print(f"Characters: {len(line)}")
    print(f"Specifics ({specifics}): {', '.join(specifics_list)}")
    print(f"Contrast: {contrast}/5 — {reason}")
    print(f"Total score: {total:.2f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
