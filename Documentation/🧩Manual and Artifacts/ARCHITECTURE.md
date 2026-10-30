# Architecture — CAPTURE.Vectorizer

How to use it and how it works inside. Three tracers, one per tier, each a copy of a file in **SCANALYZER.Like.audio** (`PODS/POD.THIN/Softapps/SCANALYZER_SUITE/SCANALYZER.Like.audio/`).

← [Wiki home](../README.md)

## Files and where they really run

| File here | Runs as | Entry point |
|---|---|---|
| `vectorizer.rs` | `graphics_suite_rs/src/vectorizer.rs` (identical) | `VectorizerEngine::convert_to_svg(img, threshold)` |
| `svg_vectorizer.py` | `PROCESSORS.sidecar_tools/svg_vectorizer.py` (identical); runs from here too | `run_batch_svg_conversion(dir)` |
| `svgConverter.ts` | `Web_Front/src/svgConverter.ts` (that copy imports `escapeHTML` from `./lib/html`) | `convertImageToSVG(fileItem, container, preset?)` |
| `display.json` | OS app walker | topic `APK.audio/Gui/Display/SCANALIZER_Extractor_Vectorizer`, no `app` key |

## Rust tracer (`vectorizer.rs`)

1. Luminance `< threshold` (128 from the server) is ink.
2. Each 4-connected ink region is flood-filled into a label map; regions of ≤ `MIN_REGION_PIXELS` (4) are dropped.
3. `trace_boundary`: every region pixel side facing a non-region pixel is a directed unit edge (clockwise around ink). Edges are chained end-to-start into closed loops — outer outline and holes — and collinear vertices merged by `drop_collinear`.
4. Each region becomes one `<path d="M … Z M … Z" fill="#gg…" fill-rule="evenodd">`; `path_count` = regions.

Reached by `apkaudio_graphics_suite to-svg --image <img> [--threshold 128] [--output out.svg]` or `POST /api/to-svg` on `serve` (default `127.0.0.1:26303`). Tests: `cd graphics_suite_rs && cargo test vectorizer`.

## Batch tracer (`svg_vectorizer.py`)

```bash
pip install --user vtracer
python3 svg_vectorizer.py <TARGET_DIR>
```

Walks for `.jpg .jpeg .png .bmp .webp .tif .tiff` and writes `<image>.svg` beside each with vtracer (colour, stacked, spline, `filter_speckle=4`, `color_precision=6`). Existing non-empty `.svg` is skipped. Stage 3 of the folder scan (`CAPTURE.FolderScanner`).

## Browser tracer (`svgConverter.ts`)

`imagetracerjs` with `KNOBS_HIGH_DETAIL_PRESET` (48 colours, `ltres`/`qtres` 0.1) traces in the page; `parseSVGData` counts paths/polygons/rects/circles and the palette; `renderSVGDataUI` shows preview, stats and the SVG source. Reached from Scanalyzer's vectorize button and from `CAPTURE.Schematics`.

Nothing here publishes on the bus.
