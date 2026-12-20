<p align="center">
  <h1 align="center">🌊 Demon Slayer — Breathing Style AR Engine</h1>
  <p align="center">
    An interactive, Demon Slayer-inspired anime VFX application. Raise your hand,
    call forth a breathing style, and watch the element come alive — Water ribbons,
    Flame dragons, Thunder arcs, and Solar slashes — all rendered live with
    Python, OpenCV, MediaPipe, and NumPy. No engine, no pre-rendered video.
  </p>
</p>

<p align="center">
  <a href="https://github.com/V3DANT-lab/demon-slayer-breathing-ar-engine"><img src="https://img.shields.io/badge/View%20on-GitHub-181717?style=for-the-badge&logo=github" alt="GitHub"/></a>
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"/>
  <img src="https://img.shields.io/badge/OpenCV-cv2-5C3EE8?style=for-the-badge" alt="OpenCV"/>
  <img src="https://img.shields.io/badge/MediaPipe-Hands-4CAF50?style=for-the-badge" alt="MediaPipe"/>
  <img src="https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy" alt="NumPy"/>
  <img src="https://img.shields.io/badge/Platform-Linux-lightgrey?style=for-the-badge" alt="Linux"/>
  <img src="https://img.shields.io/badge/RAM-4GB%20Friendly-8BC34A?style=for-the-badge" alt="Low RAM"/>
</p>

---

## 🎬 Demo Video

A live run on a real webcam — switch between **Water**, **Flame**, **Thunder**, and **Sun** Breathing with your hand signs and watch each element render in real time, with the HUD showing tracking state, active sign, intensity, and density.

<div align="center">
  <video src="demon-slayer-demo.mp4" controls muted loop playsinline width="760">
    Your browser does not support embedded video.
    <a href="assets/demon-slayer-demo.mp4">Download the demo video</a>.
  </video>
  <p><i>Live webcam capture · gesture-based style switching · running on a low-end Linux laptop</i></p>
  <p><a href="assets/demon-slayer-demo.mp4">▶ Open the video directly</a></p>
</div>

---

## 📺 Visual Preview

No pre-rendered videos — every frame is generated live from your webcam. Press `s` to capture a screenshot to `recordings/`, or run the headless demo without a camera:

```bash
python -m demon_slayer_ar.demo --seconds 10 --output demon_slayer_demo.mp4
```

---

## 📖 About

**Demon Slayer — Breathing Style AR Engine** is an interactive anime visual-effects application that turns your hand gestures into elemental breathing styles. Track your hand with MediaPipe, select a style (Water, Flame, Thunder, or Sun), and the engine renders the corresponding elemental effect — flowing water ribbons, rising fire particles, branching lightning arcs, or a golden-red solar trail — composited over your webcam feed in real time.

Built for low-end Linux laptops (4 GB RAM) with procedural OpenCV rendering only — no Three.js, no heavy 3D engines.

---

## 🍃 Breathing Styles

Switch styles with keyboard `1`–`4` or by holding the corresponding gesture.

| Style | Hand Sign (gesture) | Visual |
|-------|---------------------|--------|
| **Water Breathing** 🌊 | Index + Middle + Ring (3 fingers) | Flowing blue water ribbons, procedural wave crestlines, water dragon coiling through the frame, trailing droplets |
| **Flame Breathing** 🔥 | Thumb + Index + Middle (claw) | Orange-red flames, rising fire particles, embers, flame dragon, heat-glow luminance |
| **Thunder Breathing** ⚡ | Index + Pinky (horns) | Yellow lightning trails, branching arcs, rapid flashes, bursts on fast movement |
| **Sun Breathing** ☀️ | All fingers open (palm) | Golden-red energy trail, flame ribbons, solar circles, final slash |

---

## ⚡ Interface Features

- **Breathing style selector** — keyboard `1`–`4` or gesture
- **Live FPS counter** — real-time performance readout
- **Hand tracking indicator** — shows when a hand is detected
- **Effect intensity** — `+` / `-` to adjust
- **Particle density** — `/` to adjust
- **Recording** — `r` saves to `recordings/session.mp4`
- **Screenshot** — `s` saves a frame

---

## 🛠 Technology Stack

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"/>
  <img src="https://img.shields.io/badge/OpenCV-5C3EE8?style=for-the-badge" alt="OpenCV"/>
  <img src="https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy" alt="NumPy"/>
  <img src="https://img.shields.io/badge/MediaPipe-4CAF50?style=for-the-badge" alt="MediaPipe"/>
  <img src="https://img.shields.io/badge/Linux-lightgrey?style=for-the-badge" alt="Linux"/>
</p>

| Layer | Technology | Role |
|-------|-----------|------|
| Language | Python 3.10+ | Application logic |
| Computer Vision | OpenCV (`cv2`) | Camera capture, compositing, display |
| Hand Tracking | MediaPipe Hands | Hand landmarks, gesture classification |
| Math / Arrays | NumPy | Vectorized particle & wave math |

---

## ⚙️ How It Works

```
webcam → MediaPipe hands → gesture classification →
style switching + pipeline → procedural particles →
RGBA composite → HUD → display / record
```

1. **Tracking** — MediaPipe extracts hand landmarks from the camera frame.
2. **Gesture Classification** — Finger geometry identifies which breathing style sign you're holding.
3. **Pipeline** — A style-switching pipeline routes the gesture to the correct effect module (water, flame, thunder, or sun).
4. **Rendering** — Each effect uses a procedural particle system to draw ribbons, flames, arcs, or solar trails onto the frame, with an anime HUD overlaid.

---

## 🗂 Folder Layout

```
demon_slayer_breathing_ar_engine/
├── main.py              # Entry point (live webcam mode)
├── run.sh               # One-command launcher
├── setup.sh             # Setup only (.venv + deps)
├── requirements.txt     # Python dependencies
├── README.md            # This file
├── .gitignore
├── assets/
│   └── demon-slayer-demo.mp4   # Demo video shown at the top of this README
├── scripts/             # Helper scripts
└── demon_slayer_ar/
    ├── __init__.py
    ├── app.py           # Main loop (if present)
    ├── config.py        # Tunable constants
    ├── camera.py        # Webcam capture w/ synthetic demo fallback
    ├── hands.py         # MediaPipe tracking + gesture classification
    ├── particles.py     # Procedural particle system
    ├── pipeline.py      # Gesture → style switching + recording + UI
    ├── ui.py            # Dark anime HUD
    ├── demo.py          # Headless demo (writes MP4, no webcam needed)
    └── effects/
        ├── __init__.py
        ├── base.py
        ├── water.py
        ├── flame.py
        ├── thunder.py
        └── sun.py
```

---

## 🚀 Installation & Setup

### One command (recommended)

```bash
git clone https://github.com/V3DANT-lab/demon-slayer-breathing-ar-engine.git
cd demon-slayer-breathing-ar-engine
chmod +x run.sh setup.sh
./run.sh
```

`run.sh` creates the virtualenv, installs dependencies on first run, and launches the app with webcam + AUTO mode.

### Manual setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python main.py
```

### Headless demo (no webcam)

Verify all four breathing styles without a camera:

```bash
python -m demon_slayer_ar.demo --seconds 10 --output demon_slayer_demo.mp4
```

**Requirements:** Linux (optimized for Zorin OS / low-end 4 GB RAM), Python 3.10+, webcam (optional — demo mode runs without one). Lightweight: no Three.js, no heavy 3D engines, procedural OpenCV rendering only.

---

## 🎮 Controls

| Key | Action |
|-----|--------|
| `1`–`4` | Select breathing style (or use gesture) |
| `+` `-` | Effect intensity up / down |
| `/` | Particle density up / down |
| `r` | Start / stop recording (`recordings/session.mp4`) |
| `s` | Screenshot |
| `q` / `Esc` | Quit |

---

## ⚡ Performance Notes

Tuned for low-end 4 GB RAM hardware:
- Procedural OpenCV rendering only — no GPU required.
- Particle counts are capped to keep interactive framerates.
- Runs on CPU; MediaPipe Hands uses all available cores.

If FPS is low, close other applications (especially browsers) and ensure good lighting for hand detection.

---

## 🗺 Roadmap

- Add more breathing styles (e.g., Wind, Mist, Beast)
- Add elemental sound effects per style activation
- Add a visual style-selection HUD overlay
- Export recorded sessions as shareable clips

---

## 🤝 Contributing

1. Fork the repository.
2. Create a feature branch (`git checkout -b feature/your-feature`).
3. Commit your changes (`git commit -m "Add: your feature"`).
4. Push to the branch (`git push origin feature/your-feature`).
5. Open a Pull Request.

Please keep changes consistent with the procedural, engine-free design philosophy and document any new breathing styles or effects.

---

## 📄 License & Acknowledgements

This is a fan project inspired by the Demon Slayer anime universe. It is not affiliated with or endorsed by the original creators. Built with Python, OpenCV, MediaPipe, and NumPy.

---

<p align="center">
  <b>Total Concentration Breathing.</b> 🌊🔥⚡☀️
</p>

<p align="center">
  <a href="https://github.com/V3DANT-lab/demon-slayer-breathing-ar-engine">🔗 Repository</a> ·
  <a href="https://github.com/V3DANT-lab/demon-slayer-breathing-ar-engine/issues">🐛 Report Bug</a> ·
  <a href="https://github.com/V3DANT-lab/demon-slayer-breathing-ar-engine/requests">✨ Request Feature</a>
</p>
