# AI Research and Systems Observatory

Part of the [profile documentation index](README.md). Maintainer: Brajesh Kumar. This is a reader-oriented reference for the actual approved GitHub profile, separate from the companion website.

## 1. Purpose and presentation

The five original illustrations describe foundation models, speech systems, efficiency and proposed frontiers. Supplied specifications include English-to-Hindi Transformer corpus of 1.36 million sentence pairs, a 12-million-parameter GPT with BPE tokenizer, Whisper, Conformer/RNN-T, quantization, alignment and speculative decoding. The README explicitly says implementation specifications are not independently verified.

## 2. Scope and maintenance boundary

The observed managed region is `RESEARCH-OBSERVATORY-E14.1` in the root profile. The [main README](../../README.md) remains protected from manual modification in the current programme. Existing authorized scheduled producers remain enabled; a documentation change does not authorize an unrelated content rewrite.

## 3. Implementation and data flow

research-signals.json is a canonical record; knowledge-data.ts supplies seven module descriptions and five proposed research frontiers: retrieval-augmented generation, mixture of experts, vision transformers, diffusion models and PagedAttention/KV cache. The separate website organizes these as research views; it does not run or benchmark these models merely by displaying the illustrations.

| Source | Role |
| --- | --- |
| [`profile-system/data/public/research-signals.json`](../../profile-system/data/public/research-signals.json) | Canonical record or snapshot |
| [`world/src/knowledge-data.ts`](../../world/src/knowledge-data.ts) | Source / integration |
| [`world/src/ElectricResearch.tsx`](../../world/src/ElectricResearch.tsx) | Companion page implementation |
| [`world/src/exploration-data.ts`](../../world/src/exploration-data.ts) | Source / integration |

## 4. Observed original local assets

- [`assets/research-observatory/header.svg`](../../assets/research-observatory/header.svg)
- [`assets/research-observatory/foundation.svg`](../../assets/research-observatory/foundation.svg)
- [`assets/research-observatory/speech.svg`](../../assets/research-observatory/speech.svg)
- [`assets/research-observatory/efficiency.svg`](../../assets/research-observatory/efficiency.svg)
- [`assets/research-observatory/frontier.svg`](../../assets/research-observatory/frontier.svg)

The paths are taken from the inspected README and checked against the repository tree. External graphics are separate dependencies; a local path is not proof of redistribution permission. See [asset manifest](../../profile-system/ASSET_MANIFEST.json), [output ownership](../../profile-system/config/output-ownership.json) and [NOTICE.md](../../NOTICE.md).

## 5. Review and acceptance

Check original five art references, exact supplied values and evaluation terms, clear proposed/completed distinctions, and website static fallback. Keep performance values tied to documented source, not extrapolation.

When changing a source, review its canonical inputs and preserve all unrelated approved artwork. Verify actual path references and rendered behavior; test the companion website independently when it reuses the source. Use the relevant audit workflow and record the tested revision, exact check and outcome. Do not substitute a historic passing result for current evidence.

## 6. Limitations

Conceptual diagrams and supplied model specifications are not proof of training, publication, reproducibility or independently measured accuracy. Review [privacy](../../PRIVACY.md), [accessibility](../../ACCESSIBILITY.md) and [contribution requirements](../../CONTRIBUTING.md) before changing the presentation or provider behavior.

## 7. Further source references

- [`assets/research-observatory/`](../../assets/research-observatory/)
- [`profile-system/documentation/seo/research-signals.md`](../../profile-system/documentation/seo/research-signals.md)
