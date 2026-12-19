#!/usr/bin/env bash
# DEMON SLAYER - Breathing Style AR Engine - one-command launcher.
# Creates the virtualenv on first run, installs deps, then starts the app.
set -e
cd "$(dirname "$0")"

PY=python3
if ! command -v "$PY" >/dev/null 2>&1; then PY=python; fi

if [ ! -d ".venv" ]; then
    echo "[demon slayer] creating virtual environment (.venv)..."
    "$PY" -m venv .venv
fi

source .venv/bin/activate
if ! python -c "import mediapipe, cv2, numpy" >/dev/null 2>&1; then
    echo "[demon slayer] installing dependencies..."
    pip install --upgrade pip >/dev/null
    pip install -r requirements.txt
fi

exec python main.py "$@"
