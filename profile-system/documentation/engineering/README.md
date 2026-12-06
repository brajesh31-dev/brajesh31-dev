# Brajesh Kumar · Engineering profile

The Engineering profile preserves the original What I Work On and How I Build HTML and illustrations. Five animated frameworks and eight public evidence cards follow. The explanations below provide searchable text, source scope, and technology links behind the graphics.

- [Original content migration and hashes](original-content-migration.md)
- [What I Work On](what-i-work-on.md) · [How I Build](how-i-build.md)
- [System design](how-i-design.md) · [GitOps delivery](how-i-ship.md)
- [Security engineering](how-i-secure.md) · [Research and innovation](how-i-innovate.md)
- [Engineering decisions](how-i-make-decisions.md) · [Engineering in practice](engineering-in-practice.md)
- [Public releases](public-releases.md) · [Published packages](published-packages.md) · [Research evidence](research-evidence.md)
- [Structured public data](../../data/public/) · [E05 design specification](../design-system/enhancement-05/VISUAL_SPECIFICATION.md)

Run the following from the repository root.

```bash
python3 profile-system/generators/sections/engineering/generate.py
python3 profile-system/generators/sections/engineering/generate.py --live
python3 -m unittest discover -s profile-system/validation/tests/engineering -v
```

Offline generation uses the last verified evidence. In Actions, the existing profile refresh updates the shared GitHub snapshot before E05 checks public release and workflow metadata. A failed source retains its last verified record and status. No image uses remote visual assets at runtime.
