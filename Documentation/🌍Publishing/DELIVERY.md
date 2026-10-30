# Delivery — CAPTURE.Vectorizer

How it is built, tested and shipped, and where it lands.

← [Wiki home](../README.md)

| Step | What happens | Automated? |
|---|---|---|
| Source of truth | Scanalyzer's copies (`graphics_suite_rs/src/vectorizer.rs`, `PROCESSORS.sidecar_tools/svg_vectorizer.py`, `Web_Front/src/svgConverter.ts`). | Mirroring is by hand. |
| Build | None here. `vectorizer.rs` compiles into `apkaudio_graphics_suite`; `svgConverter.ts` builds with Scanalyzer's Vite front end; `svg_vectorizer.py` runs as-is. | Only where Scanalyzer builds them. |
| Test | `cd graphics_suite_rs && cargo test vectorizer` — 3 unit tests (L-shape keeps its corners, ring keeps its hole, speckle dropped). | No CI in this repo (no `.github/`). |
| Image | The Softapps tree is copied as source into **WEB.Frontend-Assets** (`Portal-WebStatic`, nginx), served at `/APK:Softapps/CAPTURE/CAPTURE.Vectorizer/` behind the gateway. `svg_vectorizer.py` is excluded by the root `.dockerignore` (`Softapps/**/*.py`); `vectorizer.rs` answers 404 (nginx source-type rule). Nothing here executes there. Rebuild: `PODS/POD.manager/MANAGER.Docktor/K8/up-stack.sh WEB.Frontend-Assets`. | Copy automatic on rebuild; rebuild by hand. |
| Publish | `git push` to <https://github.com/LikeDotAudio/APK.softapp.CAPTURE.Vectorizer>; `.apk.scripts/deploy_all.py` pushes every submodule. No public URL of its own. | Run by hand. |
| Smoke | `.apk.scripts/smoke.py` checks HEAD is on origin ([SMOKE](../%F0%9F%A7%A9Manual%20and%20Artifacts/SMOKE.md)). | Run by hand. |

Not automated: keeping the copies in step, any test of the Python or browser tracers, and installing `vtracer`.
