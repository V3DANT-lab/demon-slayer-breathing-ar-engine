"""Flame Breathing - orange-red flames, rising particles, embers, flame dragon."""

from __future__ import annotations

import math
import time

import cv2
import numpy as np

from demon_slayer_ar.effects.base import BaseStyle
from demon_slayer_ar import config


class FlameStyle(BaseStyle):
    def __init__(self) -> None:
        super().__init__(config.STYLE_FLAME, "Flame Breathing", (60, 80, 255))
        self.angle = 0.0

    def _render(self, frame: np.ndarray, tracker) -> np.ndarray:
        palm = tracker.palm_px(frame.shape)
        if palm is None:
            return frame
        cx, cy = palm
        center = (cx, cy - 30)
        t = time.time()
        self.angle += 0.10
        h, w = frame.shape[:2]
        overlay = frame.copy()

        # Rising fire particles from hand
        if int(t * 25) % 3 == 0:
            self.particles.emit(cx + 15 * math.sin(t * 5), cy - 20, 3,
                                90, (60, 100, 255), life=0.5, size=4, spread=0.5, gravity=-160)
        # Embers
        if int(t * 15) % 4 == 0:
            self.particles.emit(cx, cy, 2, 60, (40, 80, 255), life=0.4, size=2, spread=1.0, gravity=60)
        self.particles.update()
        self.particles.draw(frame)

        # Flame tongues around the hand
        for i in range(8):
            ang = self.angle + i * (2 * math.pi / 8)
            r = 55 + 18 * math.sin(t * 6 + i)
            length = 45 + 15 * math.sin(t * 4 + i)
            tip = (int(center[0] + math.cos(ang) * (r + length)),
                   int(center[1] + math.sin(ang) * (r + length) * 0.7))
            base = (int(center[0] + math.cos(ang) * r),
                    int(center[1] + math.sin(ang) * r * 0.7))
            alpha = 0.5 + 0.5 * math.sin(t * 7 + i)
            cv2.line(overlay, base, tip, (0, int(140 * alpha), int(255 * alpha)), 5, cv2.LINE_AA)
            cv2.circle(overlay, tip, int(6 * alpha), (80, 160, 255), -1, cv2.LINE_AA)
        cv2.addWeighted(overlay, 0.7, frame, 0.3, 0, frame)

        # Flame dragon (coiling fire shape)
        for coil in range(5):
            ang = self.angle * 1.5 + coil * (2 * math.pi / 5)
            r = 80 + 25 * math.sin(t * 4 + coil)
            px = int(center[0] + math.cos(ang) * r)
            py = int(center[1] + math.sin(ang) * r * 0.6)
            cv2.circle(frame, (px, py), max(1, int(7 * self.intensity)), (0, 120, 255), -1, cv2.LINE_AA)

        # Heat distortion-like displacement: subtle radial blur glow
        self._glow(frame, center, int(70 * self.intensity), (0, 90, 255), strength=0.35)
        self._ring(frame, center, int(55 * self.intensity), (0, 140, 255), thickness=2, alpha=0.7)

        # Core
        core = int(8 + 6 * math.sin(t * 10))
        cv2.circle(frame, center, core, (255, 255, 255), -1, cv2.LINE_AA)
        cv2.circle(frame, center, core + 5, (120, 180, 255), -1, cv2.LINE_AA)

        cv2.putText(frame, "FLAME BREATHING", (center[0] - 100, center[1] - 100),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 140, 255), 2)
        return frame
