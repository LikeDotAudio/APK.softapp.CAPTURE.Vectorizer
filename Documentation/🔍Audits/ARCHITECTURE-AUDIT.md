# 🔍 Architecture audit — CAPTURE.Vectorizer (2026-10-30)

Audited against the APK.audio multi-repo architecture standard: coupling, boundaries, duplication, contracts.
← [Audits](INDEX.md) · Improvements: [🛣Roadmap/IMPROVEMENTS.md](../%F0%9F%9B%A3Roadmap/IMPROVEMENTS.md)

## Bounded context
Retired to a pointer (2026-10-30, LOOSE-capture-capture-document). Owns only the Launch Pad tile "SVG Vectorizer Extractor" (`display.json`); the raster-to-vector code lives in SCANALYZER.Like.audio. No code, no build. Sampled: every tracked file (13).

## Context map
| Talks to | How (topic / endpoint / file / import) | Relationship |
|---|---|---|
| OS launch grid (WEB.OsApi walker) | `display.json` with `"route": "#/scanalyzer"` — a launcher pointer that opens the OS Scanalyzer window | Conformist |
| SCANALYZER.Like.audio `graphics_suite_rs` / `PROCESSORS.sidecar_tools` / `Web_Front` | README pointers only | Supplier of the real code |
| Worker-GRAPHICS_SUITE | documented job topic `APK.audio/System/Protocols/graphics_suite/outgoing/job` → `…/incoming/result` | Published Language (owned by the worker, not here) |
| SCANALYZER.Like.audio `01_CAPTURES/CAPTURE.Vectorizer` | symlink into this folder, owned by Scanalyzer; removal handed off 2026-10-30 | inbound file coupling (waiting on Scanalyzer) |

## Scorecard
| Category | Score (0–3) | Finding |
|---|---|---|
| Coupling & Cohesion | 3 | Nothing here reaches into another repo. |
| Boundary Integrity | 3 | No vendor code or payloads. |
| Duplication Control | 3 | One home now. |
| Testing & Contracts | 3 | `tests/check_pointers.py` checks the README links, the worker's `vectorize` op/topics and the manifest. |
| Change management | 3 | Manifest names only a live route; end state recorded. |
Score key: 3 meets the standard · 2 minor gaps · 1 significant gaps · 0 absent / violated.

## Findings
1. **Good — duplication removed at the source.** `README.md` records that the copies drifted twice and were deleted, and maps each removed file to its single live home with how it builds.
2. **Good — the bench path is a bus job, not a file reach.** The README documents running the vectorizer by publishing `{"job_id", "op": "vectorize", "content_b64"}` to the graphics_suite job topic and reading the result under the same `job_id`.
3. **Inbound symlink — waiting on SCANALYZER.Like.audio (handoff filed).** `SCANALYZER.Like.audio/01_CAPTURES/CAPTURE.Vectorizer` still links this folder in. This repo's side is done (README/ARCHITECTURE name it as Scanalyzer's to drop, the end state is recorded); the link itself is Scanalyzer's change.
