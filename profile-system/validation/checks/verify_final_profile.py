"""E24 read-only asset, dependency and source inventory for a fixed checkout."""
from collections import Counter
from pathlib import Path
from urllib.parse import urlsplit
from xml.etree import ElementTree as ET
import json
import re
import subprocess

from validate_readme_integration import Inventory, validate
from validate_svg import validate_svg

ROOT = Path(__file__).resolve().parents[3]
SYSTEM = ROOT / "profile-system"

def main():
    document = (ROOT / "README.md").read_text(encoding="utf-8")
    readme = validate(document, ROOT)
    manifest = json.loads((SYSTEM / "ASSET_MANIFEST.json").read_text())
    records = manifest["assets"]
    assert len({r["id"] for r in records}) == len(records), "Duplicate manifest identifiers"
    invalid, missing_inputs = [], []
    for record in records:
        path = SYSTEM / record["path"]
        try:
            validate_svg(path)
        except (ValueError, ET.ParseError, OSError) as exc:
            invalid.append(str(exc))
        for source in [record["generator"], *record.get("configuration", [])]:
            if not (SYSTEM / source).is_file():
                missing_inputs.append({"asset": record["id"], "source": source})
    workflows = sorted((ROOT / ".github/workflows").glob("*.yml"))
    unpinned = []
    for path in workflows:
        for action in re.findall(r"^\s*(?:-\s*)?uses:\s*([^\s#]+)", path.read_text(), re.M):
            if not action.startswith("./") and not re.fullmatch(r"[^@]+@[0-9a-f]{40}", action):
                unpinned.append({"workflow": path.name, "action": action})
    lock = json.loads((ROOT / "world/package-lock.json").read_text())
    missing_integrity = [k for k, v in lock["packages"].items() if k and not v.get("integrity")]
    inv = Inventory()
    inv.feed(document)
    remote = sorted(set(x for x in inv.references if urlsplit(x).scheme in ("http", "https")))
    providers = Counter(urlsplit(x).hostname for x in remote)
    result = {
        "revision": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip(),
        "readme": readme, "manifest_assets": len(records),
        "invalid_internal_svg": invalid, "missing_generator_or_config": missing_inputs,
        "workflow_definitions": len(workflows), "unpinned_direct_actions": unpinned,
        "npm_lock_entries": len(lock["packages"]) - 1, "npm_missing_integrity": missing_integrity,
        "external_reference_count": len(remote), "external_provider_inventory": dict(sorted(providers.items())),
        "scope_note": "External inventory is not a live availability check; direct action pins do not guarantee transitive dependency safety."
    }
    print(json.dumps(result, indent=2))
    if invalid or missing_inputs or unpinned or missing_integrity:
        raise SystemExit("E24 static verification identified unresolved findings")

if __name__ == "__main__":
    main()
