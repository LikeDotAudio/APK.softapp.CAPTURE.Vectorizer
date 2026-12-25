# Development ideas — CAPTURE.Vectorizer

← [Wiki home](../README.md)

These are directions that the code and history show, with their reasons. Roadmap items live only in the APK.audio root `roadmap.htm`.

## One home for code
The tool code lives beside its build and tests. A pointer repository keeps the name and the tile, so the capture family stays complete without a copy.

## In the tool
- An exact stair-step trace is reproducible and testable. A smooth trace is a different product, and the Python sidecar supplies it.
- The answer size has a limit, and the error message tells the caller what to change.
- The pointer has its own test, `tests/check_pointers.py`, so a move in the other repository fails loudly.

## One engine
The web version of this tool was deleted in SCANALYZER commit `5532d3c`. The Rust code in `graphics_suite_rs` stays. The bus worker is its way to a user without a terminal.
