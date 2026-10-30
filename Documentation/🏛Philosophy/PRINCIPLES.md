# Principles — CAPTURE.Vectorizer

The principles this code keeps, each pointed at the line that keeps it. Ecosystem rules are cited, not copied: [Refusal over fabrication](../../../../../../../Documentation/%F0%9F%8F%9BPhilosophy/Doctrine/readme.Refusal%20over%20fabrication.md), [Soft Apps](../../../../../../../Documentation/%F0%9F%8F%9BPhilosophy/Soft%20Apps/readme.Soft%20Apps.md).

← [Wiki home](../README.md)

| # | Principle | Kept by |
|---|---|---|
| 1 | **The output is the shape that was there.** The Rust tracer follows every boundary pixel edge, so an L stays an L and a ring keeps its hole (`fill-rule="evenodd"`); nothing is replaced by its bounding box. Unit tests pin it. | `vectorizer.rs:99` `trace_boundary`, `:81`, tests `:172`, `:181` |
| 2 | **Say what kind of trace it is.** The Rust trace is an exact stair-step outline; splines are vtracer's job, and the doc comment says so. | `vectorizer.rs:20–24` |
| 3 | **A tool does not guess its target.** `svg_vectorizer.py` refuses to run without a directory argument. | `svg_vectorizer.py:104` |
| 4 | **The cache is stated.** An existing non-empty `<image>.svg` is skipped; the docstring says the cache is not mtime-keyed and how to force a retrace. | `svg_vectorizer.py:33` |
| 5 | **Keep going on a bad file.** A failed trace returns `"error: …"`, is counted, and the batch continues. | `svg_vectorizer.py:54`, `:56` |
| 6 | **Tuned numbers are labelled as tuned.** The vtracer parameters are one set chosen for scanned drawings. | `svg_vectorizer.py:16`, `:43` |
| 7 | **Speckle is a stated threshold.** Regions of ≤4 pixels are dropped by a named constant. | `vectorizer.rs:17` `MIN_REGION_PIXELS` |
| 8 | **A file name is the user's text.** Every `fileItem.name` reaching `innerHTML` goes through `escapeHTML`; Scanalyzer's `Web_Front/test/filename-escaped.test.mjs` holds its copy to that. | `svgConverter.ts:113`, `:129`, `:143` |
| 9 | **A run that did nothing is not a success.** A missing target exits 1, and so does a batch with any failed trace. | `svg_vectorizer.py` `run_batch_svg_conversion` return, `sys.exit` |

## Where the code still falls short

- `svgConverter.ts` names its engine "High-Detail Hardware Knob & Vector Tracer Engine"; it is `imagetracerjs` with a preset.
- The files are copies of Scanalyzer files; a fix must land in both.
