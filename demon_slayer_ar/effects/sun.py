"""Sun Breathing - golden-red energy trail, flame ribbons, solar circles, final slash."""

from __future__ import annotations

import math
import time

import cv2
import numpy as np

from demon_slayer_ar.effects.base import BaseStyle
from demon_slayer_ar import config


class SunStyle(BaseStyle):
    def __init__(self) -> None:
        super().__init__(config.STYLE_SUN, "Sun Breathing", (60, 120, 255))
        self.angle = 0.0
        self.history = []

    def _render(self, frame: np.ndarray, tracker) -> np.ndarray:
        palm = tracker.palm_px(frame.shape)
        if palm is None:
            return frame
        cx, cy = palm
        center = (cx, cy - 25)
        t = time.time()
        self.angle += 0.11
        h, w = frame.shape[:2]

        # History trail for golden-red energy slash
        self.history.append((cx, cy, t))
        self.history = self.history[-30:]
        overlay = frame.copy()
        for i in range(1, len(self.history)):
            x1, y1, _ = self.history[i - 1]
            x2, y2, _ = self.history[i]
            alpha = i / len(self.history)
            thickness = max(1, int(8 * alpha * self.intensity * self.density))
            color = (int(40 * alpha), int(120 * alpha), int(255 * alpha))  # golden-red
            cv2.line(overlay, (int(x1), int(y1)), (int(x2), int(y2)), color, thickness, cv2.LINE_AA)
        cv2.addWeighted(overlay, 0.65, frame, 0.35, 0, frame)

        # Multiple flowing flame ribbons around hand
        for ribbon in range(6):
            ang = self.angle + ribbon * (2 * math.pi / 6) + 0.5 * math.sin(t + ribbon)
            r = 65 + 20 * math.sin(t * 3 + ribbon)
            px = int(center[0] + math.cos(ang) * r)
            py = int(center[1] + math.sin(ang) * r * 0.7)
            cv2.circle(frame, (px, py), max(1, int(6 * self.intensity)), (0, 150, 255), -1, cv2.LINE_AA)

        # Circular solar energy patterns
        for ring_r in (int(45 * self.intensity), int(80 * self.intensity)):
            self._ring(frame, center, ring_r, (0, 140, 255), thickness=2, alpha=0.6)
        # Rotating solar flare spokes
        for s in range(8):
            sa = self.angle + s * (2 * math.pi / 8)
            rr = 95
            px = int(center[0] + math.cos(sa) * rr)
            py = int(center[1] + math.sin(sa) * rr * 0.7)
            cv2.line(frame, center, (px, py), (0, 180, 255), 2, cv2.LINE_AA)

        # Particles
        if int(t * 22) % 4 == 0:
            self.particles.emit(cx, cy, 2, 70, (0, 180, 255), life=0.5, size=3, spread=0.7)
        self.particles.update()
        self.particles.draw(frame)

        self._glow(frame, center, int(65 * self.intensity), (0, 130, 255), strength=0.4)
        core = int(10 + 7 * math.sin(t * 9))
        cv2.circle(frame, center, core, (255, 255, 255), -1, cv2.LINE_AA)
        cv2.circle(frame, center, core + 5, (140, 200, 255), -1, cv2.LINE_AA)

        cv2.putText(frame, "SUN BREATHING", (center[0] - 85, center[1] - 100),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 160, 255), 2)
        return frame
