"""Verify that a generated refresh changes only the controlled README bytes."""

import subprocess
import sys
from pathlib import Path

START = b"<!-- PROFILE-SYSTEM:HEADER-E03:START -->"
END = b"<!-- PROFILE-SYSTEM:HEADER-E03:END -->"
ABOUT_START = b"<!-- PROFILE-SYSTEM:ABOUT-E04:START -->"
ABOUT_END = b"<!-- PROFILE-SYSTEM:ABOUT-E04:END -->"


def exclude(document, start, end):
    if document.count(start) != 1 or document.count(end) != 1:
        raise ValueError("Missing or duplicate E03 markers")
    prefix, tail = document.split(start, 1)
    if end not in tail:
        raise ValueError("Misordered E03 markers")
    return prefix, tail.split(end, 1)[1]


def outside(document):
    prefix, tail = exclude(document, START, END)
    if ABOUT_START in document or ABOUT_END in document:
        middle, suffix = exclude(tail, ABOUT_START, ABOUT_END)
        return prefix, middle, suffix
    return prefix, tail


if __name__ == "__main__":
    reference = subprocess.check_output(["git", "show", f"{sys.argv[1]}:README.md"])
    if outside(reference) != outside(Path("README.md").read_bytes()):
        raise SystemExit("A refresh changed README content outside the E03 boundary")
    print("Verified README refresh scope")
