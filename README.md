<div align="center">
  <img src="assets/hero-banner.svg" alt="Zela Glasses Guide — Architecture Banner" width="100%" />
</div>

<div align="center">

# Zela Glasses Guide

Zela Glasses product guide served as a Python web server, static Netlify site, Electron app, and TUI.

[![License: MIT](https://img.shields.io/badge/license-MIT-blue?style=flat-square)](LICENSE)
[![Python 3](https://img.shields.io/badge/python-3-blue?style=flat-square)](server.py)
[![Local port 8144](https://img.shields.io/badge/port-8144-informational?style=flat-square)](server.py)
[![Version 0.5.0](https://img.shields.io/badge/version-0.5.0-green?style=flat-square)](bin/zela-glasses-guide)

</div>

| Local server | Relay port | Mission presets | Version |
| :--- | :--- | :--- | :--- |
| `127.0.0.1:8144` | `8766` | `6` | `0.5.0` |

## 30-Second Quickstart

```bash
git clone https://github.com/1nc0gn30/zela-glasses-guide.git
cd zela-glasses-guide

# Start the local Python workstation on http://127.0.0.1:8144
python3 server.py --host 127.0.0.1 --port 8144

# Or launch via CLI / TUI
./bin/zela-glasses-guide
./bin/zela-glasses-guide-tui
```

Check the daemon with `./bin/zela-glasses-guide --status`, list presets with `./bin/zela-glasses-guide --presets`, or open the workbench URL printed by `./bin/zela-glasses-guide --ui` (`http://127.0.0.1:3000/tools/zela-glasses-guide`).

## How It Fits Together

```mermaid
flowchart LR
    user([Browser / TUI / Electron]) --> srv["server.py :8144"]
    srv --> web["public/index.html<br/>public/possibilities.html"]
    srv --> api["/health · /api/status<br/>/api/presets · /api/config"]
    srv --> relay["zoth-relay-mobile :8766"]
    relay --> ollama["Ollama moondream :11434"]
    relay --> tts["Kokoro v1.0 ONNX af_heart"]
```

## CLI / API

| Command / Route | Purpose |
| :--- | :--- |
| `python3 server.py --host 127.0.0.1 --port 8144` | Start the local workstation (flags: `--host`, `--port`, `--tailscale-ip`) |
| `./bin/zela-glasses-guide --status` | Check local installation and daemon status |
| `./bin/zela-glasses-guide --presets` | List the 6 wearable AI mission presets |
| `./bin/zela-glasses-guide --config` | Print the sample relay `config.yaml` |
| `./bin/zela-glasses-guide --serve PORT` | Start a standalone server on `PORT` |
| `./bin/zela-glasses-guide --ui` | Print workbench and local app URLs |
| `./bin/zela-glasses-guide-tui [--benchmark] [--frames N] [--json]` | Terminal UI and benchmark harness (default `18` frames) |
| `GET /health`, `GET /api/health` | Liveness probe (`{"ok": true, "tool": "zela-glasses-guide"}`) |
| `GET /api/status` | Daemon status, `scenes_count`, `relay_port`, vision/TTS engines |
| `GET /api/presets` | The 6 scene presets (`Repair`, `Hardware`, `Daily`, `Security`, `DevOps`, `Mobility`) |
| `GET /api/config` | Sample relay YAML (port `8766`, `moondream`, `kokoro-v1.0.onnx`, `af_heart`) |
| `/possibilities` → `/possibilities.html`, `/*` → `/index.html` | Netlify static routes (`publish = "public"`) |

## What It Does

- **Interactive Optical HUD Simulator & Config Deck**: Serves a multi-preset smart-glasses HUD simulator (`public/index.html`, `public/possibilities.html`) with 6 domain mission presets.
- **Edge Vision & Voice Pipeline Integration**: Pairs Ray-Ban Meta Smart Glasses over Tailscale WireGuard to `zoth-relay-mobile` (`:8766`, `ws://<tailscale-ip>:8766/v1/guide/stream`), integrating local `moondream` vision captioning via Ollama (`127.0.0.1:11434`), persistent `stream-json` coaching sessions with 14-turn rolling spares, and 24 kHz Kokoro v1.0 ONNX voice synthesis (`af_heart`) with barge-in cancellation.
- **Multi-Surface Delivery**: Runs as a local Python HTTP server (`127.0.0.1:8144`), a static Netlify site (`publish = "public"`), an Electron desktop app (`electron/main.cjs`), and a terminal UI (`bin/zela-glasses-guide-tui`).

## Tech Stack & Structure

- **Languages & Runtimes**: Python 3 (`server.py`), static HTML/JS/media (`public/`), Electron (`electron/main.cjs`)
- **Hosting**: Netlify (`netlify.toml` with `publish = "public"`, `/possibilities` rewrite, and `camera=(self), microphone=(self)` permissions policy)

| Path | Role |
| :--- | :--- |
| `server.py` | Local Python HTTP workstation (`127.0.0.1:8144`) |
| `public/` | Static web guide, HUD simulator assets (`frame_*.jpg`, `.glb` models, `gpu-ad-15s.mp4`), and `/possibilities` route |
| `bin/zela-glasses-guide` | CLI launcher |
| `bin/zela-glasses-guide-tui` | Terminal user interface launcher |
| `electron/main.cjs` | Electron desktop application shell |
| `netlify.toml` | Static Netlify publish config, redirects, and security/media headers |
| `prompts/motion_graphics_showreel.md` | Motion graphics showreel specification |

<details>
<summary>Repository tree</summary>

```text
zela-glasses-guide/
├── assets/hero-banner.svg
├── bin/
│   ├── zela-glasses-guide
│   └── zela-glasses-guide-tui
├── electron/main.cjs
├── netlify.toml
├── prompts/motion_graphics_showreel.md
├── public/
│   ├── index.html
│   ├── possibilities.html
│   └── assets/
├── server.py
└── tests/
    ├── test_http_guards.py
    └── test_zela_glasses_guide.py
```

</details>

## License

MIT — see [LICENSE](LICENSE).

Engineered by Neal Frazier Tech ([@1nc0gn30](https://github.com/1nc0gn30)) • [NullAI Platform](https://nullai.tech)
