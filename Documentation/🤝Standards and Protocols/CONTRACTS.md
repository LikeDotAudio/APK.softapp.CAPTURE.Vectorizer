# Contracts — CAPTURE.Vectorizer

← [Wiki home](../README.md)

The first table is kept by this repository. The other tables are kept by `SCANALYZER_SUITE/SCANALYZER.Like.audio` at the paths given. Paths under `lib/` and `SRC/` are relative to its `graphics_suite_rs/`.

## Launcher manifest
| Key | Value | Kept by |
|---|---|---|
| `id` | `SCANALIZER_Extractor_Vectorizer` (the spelling is in the file) | `display.json` |
| `group` / `subGroup` / `stage` | `Ingest & Capture` / `Scanners & Classifiers` / `10` | `display.json` |
| `route` | `#/scanalyzer` | `display.json` |
| `class` / `autostart` | `execution` / `false` | `display.json` |
| Absent on purpose | `topic`, `entry`, `app` | `display.json` |

## Command line
| Subcommand | Arguments | Kept by |
|---|---|---|
| `to-svg` | `apkaudio_graphics_suite to-svg --image <file> [--threshold 0-255] [--output <file.svg>]` | `lib/main.rs:46-113` |

## HTTP (server default `127.0.0.1:26303`, `lib/main.rs:55-61`)
| Route | Body | Reply | Kept by |
|---|---|---|---|
| `POST /api/to-svg` | image bytes | `SvgConversionResult` JSON, threshold fixed at 128 | `lib/server.rs:146` |

The server sends `Access-Control-Allow-Origin: *` (`lib/server.rs:65-69`) and checks no identity.

## MQTT (Worker-GRAPHICS_SUITE)
| Item | Value | Kept by |
|---|---|---|
| Job topic (subscribe, QoS 1) | `APK.audio/System/Protocols/graphics_suite/outgoing/job` | `SRC/src/lib.rs:214-235` |
| Result topic (publish, QoS 1, not retained) | `APK.audio/System/Protocols/graphics_suite/incoming/result` | `SRC/src/lib.rs:215-246` |
| Op | `vectorize`, mapped to `CAPTURE.Vectorizer` | `SRC/src/lib.rs:44` |
| Job fields | `job_id`, `op`, `content_b64`; `threshold` 0-255, `psm`, `whitelist` optional | `SRC/src/lib.rs` `run` |
| Reply fields | `job_id`, `tool`, `op`, `ok`, `result`, `error`, `elapsed_ms` | `SRC/src/lib.rs` `handle_job` |
| Limits | `max_job_bytes` 32 MiB, `max_side_px` 8192, `max_result_bytes` 32 MiB; `config.ini` `[graphics_suite]` can change them | `SRC/src/lib.rs:46-67` |
| Rule | A job carries bytes, never a file path | `SRC/src/lib.rs` `run` |

## Types and settings
| Item | Fields or value | Kept by |
|---|---|---|
| `SvgConversionResult` | `width`, `height`, `path_count`, `svg_xml` | `lib/vectorizer.rs:6` |
| `MIN_REGION_PIXELS` | 4; smaller regions are dropped as speckle | `lib/vectorizer.rs:17` |
| Worker reply extras | `filename` (`<stem>.svg`), `threshold` | `SRC/src/lib.rs` `run` |

## Checks in this repository
| Check | What it holds | Kept by |
|---|---|---|
| `python3 tests/check_pointers.py` | README links resolve; worker maps `vectorize` to this repo; topics match; `display.json` has a `#/` route and no `topic`, `entry` or `app` | `tests/check_pointers.py` |
