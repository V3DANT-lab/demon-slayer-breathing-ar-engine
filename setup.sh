#!/usr/bin/env bash
# Setup only: create .venv and install dependencies (no launch).
set -e
cd "$(dirname "$0")"

PY=python3
if ! command -v "$PY" >/dev/null 2>&1; then PY=python; fi

if [ ! -d ".venv" ]; then
    echo "[demon slayer] creating virtual environment (.venv)..."
    "$PY" -m venv .venv
fi

source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
echo "[demon slayer] environment ready. Launch with: ./run.sh   or: source .venv/bin/activate && python main.py"
