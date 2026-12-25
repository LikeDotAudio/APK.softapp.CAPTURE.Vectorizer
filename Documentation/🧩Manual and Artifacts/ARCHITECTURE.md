# Architecture — CAPTURE.Vectorizer

← [Wiki home](../README.md)

```
Launch Pad tile (display.json, route #/scanalyzer)
        |
        v
OS Scanalyzer window  (web app: no control for this tool today)

graphics_suite_rs (the tool code) ---> CLI · HTTP micro-API · bus worker
```

## Files here
| File | What it is |
|---|---|
| `display.json` | Launcher pointer. |
| `README.md` | Where the code went. |
| `tests/check_pointers.py` | Checks that the pointer still points at something. |

## Where the code is (under `PODS/POD.THIN/Softapps/`)
| Was here | Lives at |
|---|---|
| `vectorizer.rs` | [`SCANALYZER_SUITE/SCANALYZER.Like.audio/graphics_suite_rs/lib/vectorizer.rs`](../../../../SCANALYZER_SUITE/SCANALYZER.Like.audio/graphics_suite_rs/lib/vectorizer.rs) |
| `svg_vectorizer.py` | [`SCANALYZER_SUITE/SCANALYZER.Like.audio/PROCESSORS.sidecar_tools/svg_vectorizer.py`](../../../../SCANALYZER_SUITE/SCANALYZER.Like.audio/PROCESSORS.sidecar_tools/svg_vectorizer.py) |

Retired with no successor file: `svgConverter.ts`. SCANALYZER commit `5532d3c` deleted the old web code on 2026-11-01.

## End state (decided 2026-10-30)
This repository stays as a launcher alias. It is not archived.
