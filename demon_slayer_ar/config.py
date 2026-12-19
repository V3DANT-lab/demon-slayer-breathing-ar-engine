"""Configuration constants for the Demon Slayer Breathing Style AR Engine."""

import os

CAMERA_INDEX = int(os.environ.get("DS_CAMERA_INDEX", "0"))
FRAME_WIDTH = int(os.environ.get("DS_FRAME_WIDTH", "1280"))
FRAME_HEIGHT = int(os.environ.get("DS_FRAME_HEIGHT", "720"))
FLIP_HORIZONTAL = True
FPS_DISPLAY = True

HAND_STATIC_IMAGE_MODE = False
HAND_MAX_NUM_HANDS = 1
HAND_MODEL_COMPLEXITY = 1
HAND_MIN_DETECTION_CONFIDENCE = 0.6
HAND_MIN_TRACKING_CONFIDENCE = 0.5

GESTURE_COOLDOWN = 1.0

# Breathing styles
STYLE_WATER = "water"
STYLE_FLAME = "flame"
STYLE_THUNDER = "thunder"
STYLE_SUN = "sun"
STYLES = (STYLE_WATER, STYLE_FLAME, STYLE_THUNDER, STYLE_SUN)
STYLE_LABELS = {
    STYLE_WATER: "Water Breathing",
    STYLE_FLAME: "Flame Breathing",
    STYLE_THUNDER: "Thunder Breathing",
    STYLE_SUN: "Sun Breathing",
}

# UI colors (BGR)
UI_PANEL = (15, 15, 18)
UI_TEXT = (235, 235, 235)
UI_ACCENT = (220, 120, 60)    # nichirin orange
UI_DIM = (110, 110, 120)

# Defaults
DEFAULT_INTENSITY = 1.0
DEFAULT_DENSITY = 1.0
