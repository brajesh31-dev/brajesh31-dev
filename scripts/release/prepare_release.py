"""Prepare and verify metadata-only evidence from an immutable committed checkout."""
import argparse
import hashlib
import json
import re
import shutil
import subprocess
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[2]
VERSION = "1.0.0"
TEXT = {
    "RELEASE-NOTES.md": "docs/releases/v1.0.0/RELEASE-NOTES.md",
    "LICENSE": "LICENSE",
    "NOTICE.md": "NOTICE.md",
    "distribution-review.md": "docs/releases/v1.0.0/distribution-review.md",
}
PAYLOAD = set(TEXT) | {"npm-sbom.cdx.json", "workflow-dependencies.json", "candidate.json"}
ALL = PAYLOAD | {"manifest.json", "SHA256SUMS"}


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT, text=True).strip()


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def dump(path, data):
    path.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def package_name(path, record):
    return record.get("name") or path.rsplit("node_modules/", 1)[-1]


def dependency_path(path, name, packages):
    candidate = path
    while True:
        joined = (candidate + "/" if candidate else "") + "node_modules/" + name
        if joined in packages:
            return joined
        if not candidate:
            return None
        candidate = candidate.rsplit("/node_modules/", 1)[0] if "/node_modules/" in candidate else ""


def sbom(lock):
    packages = lock["packages"]
    root = packages[""]
    components, edges, unresolved = [], [], []
    refs = {path: "npm-lock:" + path if path else "npm-root" for path in packages}
    for path, entry in sorted(packages.items()):
        name = package_name(path, entry)
        if not name or not entry.get("version"):
            raise ValueError("Missing package identity: " + path)
        component = {
            "type": "library", "bom-ref": refs[path],
            "name": name, "version": entry["version"],
            "purl": "pkg:npm/" + quote(name, safe="/") + "@" + quote(entry["version"], safe=""),
            "properties": [
                {"name": "npm:lockfile:path", "value": path},
                {"name": "npm:lockfile:optional", "value": str(bool(entry.get("optional"))).lower()},
                {"name": "npm:lockfile:dev", "value": str(bool(entry.get("dev"))).lower()},
            ],
        }
        if path:
            if not entry.get("integrity"):
                raise ValueError("Missing lock integrity: " + path)
            component["properties"].append({"name": "npm:lockfile:integrity", "value": entry["integrity"]})
            if entry.get("license"):
                component["licenses"] = [{"license": {"name": entry["license"]}}]
            if entry.get("resolved"):
                component["externalReferences"] = [{"type": "distribution", "url": entry["resolved"]}]
            components.append(component)
        else:
            component["type"] = "application"
            root_component = component
        names = {}
        for kind in ("dependencies", "optionalDependencies", "peerDependencies", "devDependencies"):
            if kind != "devDependencies" or not path:
                names.update({name: kind for name in entry.get(kind, {})})
        targets = set()
        for name, kind in names.items():
            target = dependency_path(path, name, packages)
            if target is None:
                unresolved.append({"package": path or root["name"], "dependency": name, "kind": kind})
            else:
                targets.add(refs[target])
        edges.append({"ref": refs[path], "dependsOn": sorted(targets)})
    return {
        "bomFormat": "CycloneDX", "specVersion": "1.6", "version": 1,
        "metadata": {"component": root_component, "properties": [
            {"name": "release:scope", "value": "npm lockfile only; declared optional and platform packages included"},
            {"name": "release:unresolved-dependency-edges", "value": json.dumps(unresolved, sort_keys=True)}
        ]},
        "components": components, "dependencies": edges,
    }


def action_inventory():
    workflows = []
    for path in sorted((ROOT / ".github/workflows").glob("*.yml")):
        content = path.read_text(encoding="utf-8")
        actions = re.findall(r"^\s*(?:-\s*)?uses:\s*([^\s#]+)", content, re.M)
        for action in actions:
            if not action.startswith("./") and not re.fullmatch(r"[^@]+@[0-9a-f]{40}", action):
                raise ValueError("Unpinned action: " + action)
        workflows.append({"path": path.relative_to(ROOT).as_posix(), "direct_actions": sorted(set(actions))})
    return {"scope": "Direct workflow uses references only; not a transitive Actions/Python SBOM.",
            "workflows": workflows}


def verify(out):
    if not out.is_dir() or {p.name for p in out.iterdir()} != ALL:
        raise ValueError("Unexpected evidence inventory")
    for path in out.iterdir():
        if path.is_symlink() or not path.is_file() or not path.stat().st_size:
            raise ValueError("Invalid evidence file: " + path.name)
    manifest = json.loads((out / "manifest.json").read_text(encoding="utf-8"))
    records = manifest["files"]
    if {r["filename"] for r in records} != PAYLOAD or len(records) != len(PAYLOAD):
        raise ValueError("Manifest inventory mismatch")
    for record in records:
        path = out / record["filename"]
        if record["sha256"] != digest(path) or record["bytes"] != path.stat().st_size:
            raise ValueError("Manifest digest mismatch: " + path.name)
    expected = "".join(digest(out / name) + "  " + name + "\n" for name in sorted(PAYLOAD | {"manifest.json"}))
    if (out / "SHA256SUMS").read_text(encoding="utf-8") != expected:
        raise ValueError("Checksum inventory mismatch")
    candidate = json.loads((out / "candidate.json").read_text(encoding="utf-8"))
    if manifest["source_revision"] != candidate["source_revision"] or candidate["version"] != VERSION:
        raise ValueError("Candidate identity mismatch")
    bom = json.loads((out / "npm-sbom.cdx.json").read_text(encoding="utf-8"))
    refs = {bom["metadata"]["component"]["bom-ref"]} | {c["bom-ref"] for c in bom["components"]}
    if len(refs) != len(bom["components"]) + 1:
        raise ValueError("Duplicate SBOM component reference")
    if any(e["ref"] not in refs or not set(e["dependsOn"]) <= refs for e in bom["dependencies"]):
        raise ValueError("SBOM dependency reference mismatch")
    print(json.dumps({"source_revision": candidate["source_revision"], "files": len(ALL),
                      "npm_components": len(bom["components"]), "sha256_verified": True}, indent=2))


def prepare(out):
    if git("status", "--porcelain"):
        raise ValueError("Use a clean committed checkout")
    if out.exists():
        raise ValueError("Output directory must not exist")
    revision = git("rev-parse", "HEAD")
    package = json.loads((ROOT / "world/package.json").read_text())
    lock = json.loads((ROOT / "world/package-lock.json").read_text())
    if package["version"] != VERSION or lock["version"] != VERSION or lock["packages"][""]["version"] != VERSION or not package.get("private"):
        raise ValueError("Unexpected package version or visibility")
    out.mkdir(parents=True)
    for filename, relative in TEXT.items():
        source = ROOT / relative
        if source.is_symlink() or not source.is_file():
            raise ValueError("Invalid source: " + relative)
        shutil.copyfile(source, out / filename)
    dump(out / "npm-sbom.cdx.json", sbom(lock))
    dump(out / "workflow-dependencies.json", action_inventory())
    dump(out / "candidate.json", {
        "version": VERSION, "source_revision": revision, "source_tree": git("rev-parse", "HEAD^{tree}"),
        "scope": "metadata evidence only; no release/tag or redistribution clearance",
        "package_lock_sha256": digest(ROOT / "world/package-lock.json"),
    })
    dump(out / "manifest.json", {"source_revision": revision, "version": VERSION,
        "scope": "allowlisted metadata, not software or media distribution",
        "files": [{"filename": name, "bytes": (out / name).stat().st_size,
                   "sha256": digest(out / name),
                   "purpose": "release evidence or applicable repository notice"}
                  for name in sorted(PAYLOAD)]})
    (out / "SHA256SUMS").write_text("".join(digest(out / name) + "  " + name + "\n" for name in sorted(PAYLOAD | {"manifest.json"})), encoding="utf-8")
    verify(out)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--verify-only", action="store_true")
    args = parser.parse_args()
    out = args.output.resolve()
    if out == ROOT or ROOT in out.parents:
        parser.error("Output must be outside the repository")
    (verify if args.verify_only else prepare)(out)
