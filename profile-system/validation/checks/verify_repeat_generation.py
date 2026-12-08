"""Check repeat rendering from one committed snapshot in a disposable CI checkout.

This deliberately uses offline/default generator modes, not live collection.
A changing external snapshot is not expected to produce identical bytes.
"""
from hashlib import sha256
from pathlib import Path
import json
import subprocess
import sys
import os

ROOT = Path(__file__).resolve().parents[3]
SYSTEM = ROOT / "profile-system"
SECTIONS = ("header", "about", "engineering", "flagship", "project_universe",
            "coding_activity", "language_analytics", "github_insights",
            "contribution_universe", "achievement_milestones")

def run():
    for section in SECTIONS:
        subprocess.run([sys.executable, "-B", str(SYSTEM / "generators/sections" / section / "generate.py")],
                       cwd=ROOT, check=True, timeout=90)

def snapshot():
    paths = [ROOT / "README.md", SYSTEM / "ASSET_MANIFEST.json"]
    for name in ("generated", "data", "documentation", "resources/identity"):
        paths.extend(p for p in (SYSTEM / name).rglob("*") if p.is_file())
    return {str(p.relative_to(ROOT)):sha256(p.read_bytes()).hexdigest() for p in sorted(set(paths))}

def main():
    run()
    first = snapshot()
    run()
    second = snapshot()
    changes = sorted(p for p in first.keys() | second.keys() if first.get(p) != second.get(p))
    report = {"mode": "two consecutive default/offline section generations in an isolated checkout",
              "sections": list(SECTIONS), "files": len(second), "changed_on_second_pass": changes}
    output = Path(os.environ.get("RUNNER_TEMP", str(ROOT))) / "profile-browser-evidence"
    output.mkdir(parents=True, exist_ok=True)
    (output / "repeat-generation.json").write_text(json.dumps(report, indent=2)+"\n")
    print(json.dumps(report, indent=2))
    if changes:
        raise SystemExit("Repeated generation changed files; review before declaring idempotence")

if __name__ == "__main__":
    main()
