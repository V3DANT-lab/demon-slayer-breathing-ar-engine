"""Minimal dark anime-inspired UI overlay with controls."""

from __future__ import annotations

import time

import cv2
import numpy as np

from demon_slayer_ar import config


class UI:
    def __init__(self) -> None:
        self.style_index = 0
        self.intensity = config.DEFAULT_INTENSITY
        self.density = config.DEFAULT_DENSITY
        self.recording = False
        self.fps = 0.0
        self._t0 = time.time()
        self._frames = 0

    def tick(self) -> None:
        self._frames += 1
        now = time.time()
        dt = now - self._t0
        if dt >= 0.5:
            self.fps = self._frames / dt
            self._frames = 0
            self._t0 = now

    def style_name(self) -> str:
        return config.STYLE_LABELS[config.STYLES[self.style_index]]

    def next_style(self) -> None:
        self.style_index = (self.style_index + 1) % len(config.STYLES)

    def prev_style(self) -> None:
        self.style_index = (self.style_index - 1) % len(config.STYLES)

    def draw(self, frame: np.ndarray, hand_present: bool, current_gesture: str,
             recording: bool | None = None, screenshot: bool | None = None) -> np.ndarray:
        if recording is not None:
            self.recording = recording
        h, w = frame.shape[:2]
        panel_h = 140
        panel = np.zeros((panel_h, w, 3), dtype=np.uint8)
        panel[:] = config.UI_PANEL
        cv2.addWeighted(panel, 0.9, frame[0:panel_h], 0.1, 0, frame[0:panel_h])

        cx = 20
        cy = 26
        cv2.putText(frame, "DEMON SLAYER - BREATHING STYLE AR ENGINE", (cx, cy),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.85, config.UI_TEXT, 2)

        # Style selector
        sx = 20
        sy = 56
        cv2.putText(frame, "STYLE:", (sx, sy), cv2.FONT_HERSHEY_SIMPLEX, 0.6, config.UI_DIM, 1)
        sx += 75
        sel = config.STYLES[self.style_index]
        for s in config.STYLES:
            active = (s == sel)
            color = config.UI_ACCENT if active else config.UI_DIM
            label = config.STYLE_LABELS[s]
            cv2.putText(frame, label, (sx, sy), cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2 if active else 1)
            sx += cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, 0.6, 2)[0][0] + 22

        # Right side stats
        rx = w - 300
        cv2.putText(frame, f"FPS: {self.fps:.1f}", (rx, cy), cv2.FONT_HERSHEY_SIMPLEX, 0.65, config.UI_TEXT, 2)
        cv2.putText(frame, f"INTENSITY: {self.intensity:.1f}x", (rx, cy + 26),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, config.UI_TEXT, 1)
        cv2.putText(frame, f"DENSITY: {self.density:.1f}x", (rx, cy + 52),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, config.UI_TEXT, 1)

        # Hand tracking indicator
        hx = 20
        hy = 92
        if hand_present:
            cv2.circle(frame, (hx, hy), 9, (0, 255, 0), -1)
            cv2.putText(frame, f"TRACKING  |  sign: {current_gesture.upper()}", (hx + 20, hy + 5),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
        else:
            cv2.circle(frame, (hx, hy), 9, (60, 60, 60), -1)
            cv2.putText(frame, "NO HAND", (hx + 20, hy + 5), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (120, 120, 120), 1)

        # Controls hint bottom
        controls = ("[1-4] style  [+-] intensity  [/] density  [r] record  [s] screenshot  [q] quit")
        cv2.putText(frame, controls, (20, panel_h - 12), cv2.FONT_HERSHEY_SIMPLEX, 0.5, config.UI_DIM, 1)

        # Recording badge
        if self.recording:
            cv2.circle(frame, (w - 30, panel_h - 22), 10, (0, 0, 255), -1)
            cv2.putText(frame, "REC", (w - 70, panel_h - 18), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2)

        # Screenshot flash
        if screenshot:
            flash = np.full((h, w, 3), 255, dtype=np.uint8)
            cv2.addWeighted(flash, 0.25, frame, 0.75, 0, frame)
            cv2.putText(frame, "SCREENSHOT", (w // 2 - 100, h // 2),
                        cv2.FONT_HERSHEY_SIMPLEX, 1.0, (255, 255, 255), 3)

        return frame
