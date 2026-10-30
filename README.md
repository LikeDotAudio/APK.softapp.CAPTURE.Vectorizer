# CAPTURE.Vectorizer

> 📷 **SVG Vectorizer Extractor** — the raster-to-SVG tracers of the Scanalyzer, filed as their own repository in the APK.audio Softapps tree.

📚 **Wiki:** [Documentation/README.md](Documentation/README.md) — [principles](Documentation/%F0%9F%8F%9BPhilosophy/PRINCIPLES.md), [architecture](Documentation/%F0%9F%A7%A9Manual%20and%20Artifacts/ARCHITECTURE.md), [delivery](Documentation/%F0%9F%8C%8DPublishing/DELIVERY.md).

---

## 🧩 Architectural Role
* **Family**: Softapps · `CAPTURE` (data capture, ingestion and scrapers)
* **Category**: `Scanalyzer` group, sub-group `1 · Scan` (`display.json`)
* **Pipeline Stage**: `10` — Device Under Test (`display.json` `"stage": "10"`)

---

## ⚙️ Repository Overview
Three tracers, one per tier, all **copied from the Scanalyzer**. Only `svg_vectorizer.py` runs from this folder; the other two need the crate or the web app they were copied out of. `SCANALYZER.Like.audio/01_CAPTURES/sync_copies.py --check` (run by the root `scanalyzer.yml`) fails on any drift from the Scanalyzer originals; `--write` copies them over.

| File here | Original (paths under `PODS/POD.THIN/Softapps/SCANALYZER_SUITE/SCANALYZER.Like.audio/`) | What it does |
|---|---|---|
| `svg_vectorizer.py` | `PROCESSORS.sidecar_tools/svg_vectorizer.py` — identical | Batch CLI, stage 3 of the folder scan: walks a directory for `.jpg .jpeg .png .bmp .webp .tif .tiff`, writes `<image>.svg` beside each with **vtracer** (colour, stacked, spline; `filter_speckle=4`, `color_precision=6`, tuned for scanned engineering drawings). Skips an existing non-empty `.svg` — delete it to force a retrace. |
| `vectorizer.rs` | `graphics_suite_rs/src/vectorizer.rs` — identical | `VectorizerEngine::convert_to_svg(img, threshold)`: luminance threshold, flood-fill of each 4-connected dark region (≤4 px dropped as speckle), then a pixel-edge boundary trace (`trace_boundary`): outline and holes become closed sub-paths of one `<path fill-rule="evenodd">` in the seed pixel's grey — the region's exact stair-step shape, collinear runs merged. Unit tests: `cargo test vectorizer` in `graphics_suite_rs`. Called by `graphics_suite_rs` for `to-svg` on the CLI and `POST /api/to-svg` on its server. |
| `svgConverter.ts` | `Web_Front/src/svgConverter.ts` — identical | Browser `convertImageToSVG(fileItem, container, preset?)`: traces in the page with `imagetracerjs` using `KNOBS_HIGH_DETAIL_PRESET` (48 colours, `ltres`/`qtres` 0.1), then reports width, height, viewBox, path/polygon/rect/circle counts, palette and size ratio. Imports `./types`, `./tree`, `./ocr`, `./imageAnalyzer`, which are not here. |

---

## 🚀 Usage & Integration
* **Web Portal Entry**: none of its own. `display.json` has no `entry`/`tech` and the folder has no page, so the OS application walker (`PODS/POD.THIN/WEB.OsApi/SRC/server.py`, `walk_project()`) lists it as a **folder** app at stage 10. The working screen is the Scanalyzer's vectorize button (also reached from `CAPTURE.Schematics`).
* **Run the batch tracer**:
  ```bash
  pip install --user vtracer
  python3 svg_vectorizer.py <TARGET_DIR>
  ```
  There is no default directory; without an argument it exits with its usage line. A missing target exits 1, as does a batch where any trace failed. It needs `vtracer` importable — on 2026-10-30 this machine did not have it, so the script stops at `import vtracer`.
* **Run the Rust tracer**: from `graphics_suite_rs`, `cargo run -- to-svg --image <image> [--threshold 128] [--output out.svg]`, or `cargo run -- serve` (default `127.0.0.1:26303`) and `POST /api/to-svg`.
* **Tests**: the unit tests in `vectorizer.rs` run in the Scanalyzer crate (`cd graphics_suite_rs && cargo test vectorizer`); none run from this folder.
* **Remote Repository**: `https://github.com/LikeDotAudio/APK.softapp.CAPTURE.Vectorizer.git`
* **MQTT**: the manifest names `APK.audio/Gui/Display/SCANALIZER_Extractor_Vectorizer` as its display topic; no code in this repository publishes or subscribes.

---

## 🏛 Philosophy
What the code actually does, in the ecosystem's vocabulary (`Documentation/🏛Philosophy`):

* **A tool does not guess its target.** `svg_vectorizer.py` refuses to run without a directory argument (`sys.exit("usage: …(no default — see the contract above)")`).
* **The expensive thing is cached, and the cache is stated.** The `.svg` sidecar is skipped when present and non-empty, and the docstring says plainly that the cache is *not* mtime-keyed and how to invalidate it (`svg_vectorizer.py`).
* **Keep going on a bad file.** A failed trace returns `"error: …"`, is counted and printed, and the batch carries on (`convert_single_image_to_svg()` / `run_batch_svg_conversion()`).
* **Tuned numbers are labelled as tuned.** The vtracer parameters are documented as one set chosen for scanned drawings, not defaults (`svg_vectorizer.py` docstring).
* **Thick core, soft front.** The same job exists as a Rust engine (`vectorizer.rs`) and an in-browser fallback (`svgConverter.ts`), meeting over HTTP rather than by linking.

---

## ⚠️ Known gaps
* `vectorizer.rs` traces exact pixel outlines, not smoothed curves; for splines use `svg_vectorizer.py` (vtracer).
* The files are copies; `svgConverter.ts` has already drifted from its original.

## 🛣 Plans
Plans live only in `Documentation/🛣Roadmap/roadmap.htm` at the APK.audio root.

<!-- wiki:smoke -->
**Smoke test** — ✅ PASS 1/1 since 2026-10-30 12:51 EDT — [results](Documentation/%F0%9F%A7%A9Manual%20and%20Artifacts/SMOKE.md)
<!-- /wiki:smoke -->
