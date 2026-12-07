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
CODING_START = b"<!-- PROFILE-SYSTEM:CODING-ACTIVITY-E08:START -->"
CODING_END = b"<!-- PROFILE-SYSTEM:CODING-ACTIVITY-E08:END -->"


def exclude(document, start, end):
    if document.count(start) != 1 or document.count(end) != 1:
        raise ValueError("Missing or duplicate controlled README markers")
    prefix, tail = document.split(start, 1)
    if end not in tail:
        raise ValueError("Misordered controlled README markers")
    return prefix, tail.split(end, 1)[1]


def outside(document):
    # Compare all unmanaged bytes and marker order, independent of generator ownership.
    ordered = [(START, END), (ABOUT_START, ABOUT_END), (FLAGSHIP_START, FLAGSHIP_END),
               (ENGINEERING_START, ENGINEERING_END), (UNIVERSE_START, UNIVERSE_END),
               (CODING_START, CODING_END)]
    gaps = []
    remaining = document
    for start, end in ordered:
        if start not in document and end not in document:
            if start == START:
                raise ValueError("Missing header")
            continue
        if document.count(start) != 1 or document.count(end) != 1:
            raise ValueError("Missing or duplicate controlled README markers")
        gap, remaining = exclude(remaining, start, end)
        if start == CODING_START and gap not in (b"\n\n", b"\r\n\r\n"):
            raise ValueError("Coding Activity must directly follow the Project Universe")
        gaps.extend((start, gap))
    return tuple(gaps) + (remaining,)


if __name__ == "__main__":
    reference = subprocess.check_output(["git", "show", f"{sys.argv[1]}:README.md"])
    current = Path("README.md").read_bytes()
    if sys.argv[2:] == ["--e07-only"]:
        if exclude(reference, UNIVERSE_START, UNIVERSE_END) != exclude(current, UNIVERSE_START, UNIVERSE_END):
            raise SystemExit("E07.1 changed README bytes outside the Project Universe boundaries")
        print("Verified E07.1 README scope")
    elif sys.argv[2:] == ["--e08-migration"]:
        sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
        from generators.sections.coding_activity.readme import outside_block, remove_legacy
        if remove_legacy(reference) != outside_block(current):
            raise SystemExit("E08 migration changed unrelated README bytes")
        print("Verified Coding Activity migration and all unrelated README bytes")
    else:
        sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
        from generators.sections.achievement_milestones import generate as e12
        if e12.START in reference and e12.START not in current:
            raise SystemExit("E12 milestone block disappeared")
        current = e12.outside_block(current)
        reference = e12.outside_block(reference)
        from generators.sections.contribution_universe import readme as e11
        if e11.START in current or e11.END in current:
            current = e11.outside_block(current)
            if e11.START in reference or e11.END in reference:
                reference = e11.outside_block(reference)
            else:
                reference = e11.remove_legacy(reference)
            if e11.remove_legacy(current) != current:
                raise SystemExit("Legacy contribution graphics reappeared")
        elif e11.START in reference or e11.END in reference:
            raise SystemExit("E11 controlled block disappeared")
        from generators.sections.github_insights import readme as e10
        if e10.START in current or e10.END in current:
            current = e10.outside_block(current)
            if e10.START in reference or e10.END in reference:
                reference = e10.outside_block(reference)
            else:
                reference = e10.remove_legacy(reference)
            if e10.remove_legacy(current) != current:
                raise SystemExit("Legacy GitHub statistics reappeared")
        elif e10.START in reference or e10.END in reference:
            raise SystemExit("E10 controlled block disappeared")
        from generators.sections.language_analytics import readme as e09
        if e09.START in current or e09.END in current:
            # Strip the new managed block, then compare exactly the authorized initial cleanup.
            current = e09.outside_block(current)
            if e09.START in reference or e09.END in reference:
                reference = e09.outside_block(reference)
            else:
                reference = e09.remove_legacy(reference)
            if e09.remove_legacy(current) != current:
                raise SystemExit("Legacy language analytics content reappeared")
        if outside(reference) != outside(current):
            raise SystemExit("A refresh changed README content outside the controlled boundaries")
        print("Verified README refresh scope")
