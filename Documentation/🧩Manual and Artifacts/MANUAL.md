# Manual — CAPTURE.Vectorizer

← [Wiki home](../README.md)

## Purpose
This repository is a launcher for the SVG Vectorizer tool. The tool code is in SCANALYZER.Like.audio. The tool can turn the dark areas of a raster image into SVG paths.

## Before you start
1. Get the APK.audio monorepo with its submodules.
2. To use the command line or the server, build `graphics_suite_rs` with `cargo build`.

## What the launcher tile does
1. Open the Launch Pad.
2. Select **SVG Vectorizer Extractor (opens Scanalyzer)**.
3. The OS opens the Scanalyzer window.

CAUTION: The Scanalyzer web app has no control that runs this tool. Use one of the methods below.

![Scanalyzer window that the tile opens](../%F0%9F%93%B8Shots/scanalyzer.png)

*The Scanalyzer start page, from the built web app.*

## Use the command line
1. Open a terminal in `SCANALYZER.Like.audio/graphics_suite_rs`.
2. Run this command.

```bash
apkaudio_graphics_suite to-svg --image <file> [--threshold 0-255] [--output <file.svg>]
```

3. Read the result in the terminal.

## Use the local server
1. Start the server with `serve`, a built web folder and a folder to scan.

```bash
apkaudio_graphics_suite serve --static-dir <web folder> --scan-root <folder>
```

2. The server listens on `127.0.0.1:26303`.
3. Send the request from the table in Contracts.

WARNING: The server has no password and allows requests from any web origin. Keep the default host `127.0.0.1`.

## Use the bus worker
1. Start the Worker-GRAPHICS_SUITE stack from `graphics_suite_rs/Docker/`.
2. Publish a job to `APK.audio/System/Protocols/graphics_suite/outgoing/job`.

```json
{"job_id": "demo-1", "op": "vectorize", "content_b64": "<image bytes in base64>"}
```

3. Read the answer on `APK.audio/System/Protocols/graphics_suite/incoming/result`.
4. Match the answer by `job_id`.

## Trace a folder of images
1. Run the script with the folder path.

```bash
python3 PROCESSORS.sidecar_tools/svg_vectorizer.py <folder>
```

2. The script writes one `.svg` file beside each image.

## The result
CAUTION: The Python script `svg_vectorizer.py` writes beside each image, and keeps an existing `.svg`. Delete the file to trace again.

| Field | Meaning |
|---|---|
| `threshold` | A pixel with luminance below this value is ink. The default is 128. |
| `path_count` | The number of dark regions. Each region is one path with its holes. |

![Result of the pointer check](../%F0%9F%93%B8Shots/vec.png)

*Output of `python3 tests/check_pointers.py`.*

## Troubleshooting
| Problem | Cause | Action |
|---|---|---|
| The reply says the SVG is too large | The image has too many regions. | Increase the threshold value, or send a smaller image. |
| `ModuleNotFoundError: vtracer` | The Python module is missing. | Install `vtracer`, or use `to-svg`. |

## Limits
- The outline follows the pixel edges. It is not a smooth curve.
- The Python script needs the `vtracer` module. Without it the script stops with a traceback.
- This repository has no program of its own.
