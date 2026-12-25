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
| `to-svg` | `apkaudio_graphics_suite to-svg --image <file> [--threshold 0-255] [--output <file.svg>]` | `lib/main.rs:90` |

## HTTP (server default `127.0.0.1:26303`, `lib/main.rs:50-53`)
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
| `MIN_REGION_PIXELS` | 4; a region of 4 pixels or fewer is dropped as speckle (`pixels.len() <= MIN_REGION_PIXELS`, line 62) | `lib/vectorizer.rs:17` |
| Worker reply extras | `filename` (`<stem>.svg`), `threshold` | `SRC/src/lib.rs` `run` |

## Checks in this repository
| Check | What it holds | Kept by |
|---|---|---|
| `python3 tests/check_pointers.py` | README links resolve; worker maps `vectorize` to this repo; topics match; `display.json` has a `#/` route and no `topic`, `entry` or `app` | `tests/check_pointers.py` |

## Server options and limits

| Item | Value | Kept by |
|---|---|---|
| `serve` options | `--static-dir`, `--scan-root` (required), `--inventory` (optional), `-h` host, `-p` port | `lib/main.rs:47-64` |
| Request body | read with no size limit; an image is decoded with no size limit | `lib/server.rs:80-82` |
| Exported functions | `convert_to_svg` (`lib/vectorizer.rs:25`) | |

## Worker settings and container

| Item | Value | Kept by |
|---|---|---|
| Retained topics | `.../graphics_suite/config` and `.../graphics_suite/incoming/api` | plugin runner, `SRC/config.ini` |
| `config.ini` `[graphics_suite]` | `raise` (`compose`), `enabled`, `max_job_bytes`, `max_side_px`, `max_result_bytes` | `SRC/config.ini` |
| `tool` value in a reply | `SCANALYZER.Like.audio/graphics_suite_rs` | `SRC/src/lib.rs:38` |
| Telemetry | `GET /status`, `GET /telemetry` on `127.0.0.1:8231`; `APK_TELEMETRY_PORT` moves it, 0 turns it off | `SRC/agent.toml` |
| Container | `Worker-GRAPHICS_SUITE`; no published port | `Docker/docker-compose.yml` |
| Environment | `APK_POD`, `MQTT_HOST`, `MQTT_PORT` (from `APK_WORKER_MQTT_HOST` / `_PORT`), `APK_MQTT_USERNAME`, `APK_MQTT_PASSWORD`, `APK_NODE`, `APK_IMAGE_REV` | `Docker/docker-compose.yml` |

## Audit coverage

Read in full: `README.md` and `display.json` of this repository, and `tests/check_pointers.py`; `lib/main.rs` and `lib/server.rs` of `graphics_suite_rs`. Read in part (the cited items only): `lib/vectorizer.rs`, `SRC/src/lib.rs` (lines 1-330), `SRC/config.ini`, `SRC/agent.toml`, the compose file. Not read: the licence and the other files of the Scanalyzer. Nothing was built or run.
