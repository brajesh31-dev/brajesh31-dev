# Developer Playground and Terminal

Part of the [profile documentation index](README.md). Maintainer: Brajesh Kumar. This is a reader-oriented reference for the actual approved GitHub profile, separate from the companion website.

## 1. Purpose and presentation

The README contains the BrajeshOS boot sequence, Engineering Command Center, Developer File Explorer, RPG workshop, sanctuary, Git Animals farm and Tetris arcade graphic. The nested Quote Lounge is E17.1. The native Tetris link opens an external playable game; the README artwork is an animated demonstration.

## 2. Scope and maintenance boundary

The observed managed region is `DEVELOPER-PLAYGROUND-E17` in the root profile. The [main README](../../README.md) remains protected from manual modification in the current programme. Existing authorized scheduled producers remain enabled; a documentation change does not authorize an unrelated content rewrite.

## 3. Implementation and data flow

The original playground art remains under assets/developer-playground. Git Animals is a remote image and external destination. The companion website has local BrajeshOS, RPG and Arcade interactions. Their behavior is separate from the README: predefined terminal commands and local demonstrations do not execute arbitrary operating-system commands. See the individual website implementation for actual game state.

| Source | Role |
| --- | --- |
| [`world/src/ElectricControl.tsx`](../../world/src/ElectricControl.tsx) | Companion page implementation |
| [`world/src/ElectricRpg.tsx`](../../world/src/ElectricRpg.tsx) | Companion page implementation |
| [`world/src/ElectricArcade.tsx`](../../world/src/ElectricArcade.tsx) | Companion page implementation |
| [`world/src/arcade-engine.ts`](../../world/src/arcade-engine.ts) | Source / integration |

## 4. Observed original local assets

- [`assets/developer-playground/boot-sequence.svg`](../../assets/developer-playground/boot-sequence.svg)
- [`assets/developer-playground/command-center.svg`](../../assets/developer-playground/command-center.svg)
- [`assets/developer-playground/file-explorer.svg`](../../assets/developer-playground/file-explorer.svg)
- [`assets/developer-playground/rpg-workshop.svg`](../../assets/developer-playground/rpg-workshop.svg)
- [`assets/developer-playground/developer-sanctuary.svg`](../../assets/developer-playground/developer-sanctuary.svg)
- [`assets/developer-playground/tetris-arcade.svg`](../../assets/developer-playground/tetris-arcade.svg)
- [`assets/developer-playground/quote-lounge-header.svg`](../../assets/developer-playground/quote-lounge-header.svg)
- [`assets/developer-playground/midnight-studio.svg`](../../assets/developer-playground/midnight-studio.svg)
- [`assets/developer-playground/quote-lounge-footer.svg`](../../assets/developer-playground/quote-lounge-footer.svg)

The paths are taken from the inspected README and checked against the repository tree. External graphics are separate dependencies; a local path is not proof of redistribution permission. See [asset manifest](../../profile-system/ASSET_MANIFEST.json), [output ownership](../../profile-system/config/output-ownership.json) and [NOTICE.md](../../NOTICE.md).

## 5. Review and acceptance

Check five primary local illustrations, farm destination, Tetris link and nested quote boundaries. Review labels so a visual terminal is not mistaken for a live shell. Test keyboard and motion in the companion site separately.

When changing a source, review its canonical inputs and preserve all unrelated approved artwork. Verify actual path references and rendered behavior; test the companion website independently when it reuses the source. Use the relevant audit workflow and record the tested revision, exact check and outcome. Do not substitute a historic passing result for current evidence.

## 6. Limitations

The GitHub profile does not execute commands, play the local website games or provide persistent global game scores. Review [privacy](../../PRIVACY.md), [accessibility](../../ACCESSIBILITY.md) and [contribution requirements](../../CONTRIBUTING.md) before changing the presentation or provider behavior.

## 7. Further source references

- [`assets/developer-playground/`](../../assets/developer-playground/)
