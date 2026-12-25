# Character — CAPTURE.Vectorizer

← [Wiki home](../README.md)

This repository is small. It is a signpost for the SVG Vectorizer tool. Its character is mostly the character of the code that it points to.

## It refuses to keep a second copy
The README records the scar: copies kept by a sync script drifted twice (`ocr.ts`, `svgConverter.ts`). The copies were removed, and the tile stayed.

## The voice of the code
These lines are from the files that this repository points to.

> the outer outline and every hole become closed sub-paths of one `<path>` filled with `fill-rule="evenodd"`, so the SVG reproduces the region's pixel shape exactly (a stair-step outline, not a smoothed curve
> — `lib/vectorizer.rs:20-24`

> Must not: guess its target
> — `PROCESSORS.sidecar_tools/svg_vectorizer.py:9`

## An odd choice
There are two tracers. The Rust one keeps the exact pixel shape. The Python one makes splines, with values chosen against scanned engineering drawings (`filter_speckle` 4, `color_precision` 6).

## A scar that is still open
The `display.json` description says: "raster-to-SVG tracer that runs in its file inspector and the Worker-GRAPHICS_SUITE `vectorize` job". The current web app does not run that tool from a control. SCANALYZER commit `5532d3c` (2026-11-01) deleted the old web code.
