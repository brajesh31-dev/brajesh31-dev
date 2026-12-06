"""Verify that a generated refresh changes only the controlled README bytes."""

import subprocess
import sys
from pathlib import Path

START = b"<!-- PROFILE-SYSTEM:HEADER-E03:START -->"
END = b"<!-- PROFILE-SYSTEM:HEADER-E03:END -->"


def outside(document):
    if document.count(START) != 1 or document.count(END) != 1:
        raise ValueError("Missing or duplicate E03 markers")
    prefix, tail = document.split(START, 1)
    if END not in tail:
        raise ValueError("Misordered E03 markers")
    return prefix, tail.split(END, 1)[1]


if __name__ == "__main__":
    reference = subprocess.check_output(["git", "show", f"{sys.argv[1]}:README.md"])
    if outside(reference) != outside(Path("README.md").read_bytes()):
        raise SystemExit("A refresh changed README content outside the E03 boundary")
    print("Verified README refresh scope")
