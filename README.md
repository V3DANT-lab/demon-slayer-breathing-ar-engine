# Demon Slayer — Breathing Style AR Engine

Interactive Demon Slayer-inspired anime visual effects application using **Python, OpenCV, MediaPipe and NumPy**. Uses hand tracking and body movement to generate elemental anime sword/breathing effects in real time.

## Breathing Styles

| Style | Hand Sign (gesture) | Visual |
|-------|---------------------|--------|
| Water Breathing | Index + Middle + Ring (3 fingers) | Flowing blue water ribbons, procedural waves, water dragon, droplets |
| Flame Breathing | Thumb + Index + Middle (claw) | Orange-red flames, rising fire particles, embers, flame dragon, heat glow |
| Thunder Breathing | Index + Pinky (horns) | Yellow lightning trails, branching arcs, rapid flashes, burst on fast movement |
| Sun Breathing | All fingers open (palm) | Golden-red energy trail, flame ribbons, solar circles, final slash |

## Interface

- Breathing style selector (keyboard 1-4 or gesture)
- Live FPS counter
- Hand tracking indicator
- Effect intensity (`+` / `-`)
- Particle density (`/`)
- Recording button (`r`) — saves to `recordings/session.mp4`
- Screenshot button (`s`)

## Folder layout

```
demon_slayer_breathing_ar_engine/
├── main.py              # Entry point (live webcam mode)
├── run.sh               # One-command launcher
├── setup.sh             # Setup only (.venv + deps)
├── requirements.txt
├── .gitignore
├── README.md
└── demon_slayer_ar/
    ├── __init__.py
    ├── config.py        # Tunable constants
    ├── camera.py        # Webcam capture w/ synthetic demo fallback
    ├── hands.py         # MediaPipe tracking + gesture classification
    ├── particles.py     # Procedural particle system
    ├── pipeline.py      # Gesture -> style switching + recording + UI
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

## Quick start

```bash
cd demon_slayer_breathing_ar_engine
chmod +x run.sh setup.sh
./run.sh
```

Controls in the live window: `q` or `ESC` to quit.

## Headless demo (no webcam)

Verify all four breathing styles without a camera:

```bash
python -m demon_slayer_ar.demo --seconds 10 --output demon_slayer_demo.mp4
```

## Requirements

- Linux (optimized for Zorin OS / low-end 4GB RAM laptop)
- Python 3.10+
- Webcam (optional — demo mode runs without one)

Lightweight: no Three.js, no heavy 3D engines, procedural OpenCV rendering only.
