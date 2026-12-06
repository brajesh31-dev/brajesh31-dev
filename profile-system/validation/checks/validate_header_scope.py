"""Verify that a generated refresh changes only the controlled README bytes."""

import subprocess
import sys
from pathlib import Path

START = b"<!-- PROFILE-SYSTEM:HEADER-E03:START -->"
END = b"<!-- PROFILE-SYSTEM:HEADER-E03:END -->"
ABOUT_START = b"<!-- PROFILE-SYSTEM:ABOUT-E04:START -->"
ABOUT_END = b"<!-- PROFILE-SYSTEM:ABOUT-E04:END -->"
ENGINEERING_START = b"<!-- PROFILE-SYSTEM:ENGINEERING-E05:START -->"
ENGINEERING_END = b"<!-- PROFILE-SYSTEM:ENGINEERING-E05:END -->"
FLAGSHIP_START = b"<!-- PROFILE-SYSTEM:FLAGSHIP-PROJECTS-E06:START -->"
FLAGSHIP_END = b"<!-- PROFILE-SYSTEM:FLAGSHIP-PROJECTS-E06:END -->"
UNIVERSE_START = b"<!-- PROFILE-SYSTEM:PROJECT-UNIVERSE-E07:START -->"
UNIVERSE_END = b"<!-- PROFILE-SYSTEM:PROJECT-UNIVERSE-E07:END -->"


def exclude(document, start, end):
    if document.count(start) != 1 or document.count(end) != 1:
        raise ValueError("Missing or duplicate controlled README markers")
    prefix, tail = document.split(start, 1)
    if end not in tail:
        raise ValueError("Misordered controlled README markers")
    return prefix, tail.split(end, 1)[1]


def outside(document):
    prefix, tail = exclude(document, START, END)
    if FLAGSHIP_START in document or FLAGSHIP_END in document:
        middle, suffix = exclude(tail, FLAGSHIP_START, FLAGSHIP_END)
        prefix, tail = (prefix, middle), suffix
    if ABOUT_START in document or ABOUT_END in document:
        middle, suffix = exclude(tail, ABOUT_START, ABOUT_END)
        if ENGINEERING_START in document or ENGINEERING_END in document:
            gap, remainder = exclude(suffix, ENGINEERING_START, ENGINEERING_END)
            if UNIVERSE_START in remainder or UNIVERSE_END in remainder:
                gap_after_engineering, trailing = exclude(remainder, UNIVERSE_START, UNIVERSE_END)
                return prefix, middle, gap, gap_after_engineering, trailing
            return prefix, middle, gap, remainder
        return prefix, middle, suffix
    return prefix, tail


if __name__ == "__main__":
    reference = subprocess.check_output(["git", "show", f"{sys.argv[1]}:README.md"])
    current = Path("README.md").read_bytes()
    if sys.argv[2:] == ["--e07-only"]:
        if exclude(reference, UNIVERSE_START, UNIVERSE_END) != exclude(current, UNIVERSE_START, UNIVERSE_END):
            raise SystemExit("E07.1 changed README bytes outside the Project Universe boundaries")
        print("Verified E07.1 README scope")
    elif outside(reference) != outside(current):
        raise SystemExit("A refresh changed README content outside the controlled boundaries")
    else:
        print("Verified README refresh scope")
