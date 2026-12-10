<div align="center">
  <img src="assets/hero-banner.svg" alt="Zela Glasses Guide — Architecture Banner" width="100%" />
</div>

# Zela Glasses Guide

Interactive Zela Glasses product guide delivered as a Python web server, static Netlify site, Electron app, and TUI.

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

## Quickstart

```bash
git clone https://github.com/1nc0gn30/zela-glasses-guide.git
cd zela-glasses-guide

# Start the local Python workstation on http://127.0.0.1:8144
python3 server.py --host 127.0.0.1 --port 8144

# Or launch via CLI / TUI
./bin/zela-glasses-guide
./bin/zela-glasses-guide-tui
```

---

Engineered by Neal Frazier Tech ([@1nc0gn30](https://github.com/1nc0gn30)) • [NullAI Platform](https://nullai.tech)
