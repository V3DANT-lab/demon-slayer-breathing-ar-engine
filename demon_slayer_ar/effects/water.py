"""Water Breathing - flowing blue water ribbons + water dragon."""

from __future__ import annotations

import math
import time

import cv2
import numpy as np

from demon_slayer_ar.effects.base import BaseStyle
from demon_slayer_ar import config


class WaterStyle(BaseStyle):
    def __init__(self) -> None:
        super().__init__(config.STYLE_WATER, "Water Breathing", (255, 180, 60))
        self.angle = 0.0
        self.history = []

    def _render(self, frame: np.ndarray, tracker) -> np.ndarray:
        palm = tracker.palm_px(frame.shape)
        if palm is None:
            return frame
        cx, cy = palm
        center = (cx, cy - 20)
        t = time.time()
        self.angle += 0.09
        h, w = frame.shape[:2]

        # Flowing water ribbons following hand movement
        self.history.append((cx, cy, t))
        self.history = self.history[-25:]
        overlay = frame.copy()
        for i in range(1, len(self.history)):
            x1, y1, _ = self.history[i - 1]
            x2, y2, _ = self.history[i]
            alpha = i / len(self.history)
            thickness = max(1, int(7 * alpha * self.intensity * self.density))
            color = (int(255 * alpha), int(200 * alpha), int(80 * alpha))
            cv2.line(overlay, (int(x1), int(y1)), (int(x2), int(y2)), color, thickness, cv2.LINE_AA)
        cv2.addWeighted(overlay, 0.6, frame, 0.4, 0, frame)

        # Water dragon around hand (coiling sinusoidal shape)
        for coil in range(6):
            ang = self.angle + coil * (2 * math.pi / 6)
            r = 70 + 30 * math.sin(t * 3 + coil)
            px = int(center[0] + math.cos(ang) * r)
            py = int(center[1] + math.sin(ang) * r * 0.6 + 20 * math.sin(t * 5 + coil))
            cv2.circle(frame, (px, py), max(1, int(6 * self.intensity)), (160, 230, 255), -1, cv2.LINE_AA)

        # Droplets / splashes
        if int(t * 20) % 5 == 0:
            self.particles.emit(cx, cy, 2, 40, (160, 230, 255), life=0.5, size=3, spread=0.8, gravity=120)
        self.particles.update()
        self.particles.draw(frame)

        self._ring(frame, center, int(60 * self.intensity), (120, 200, 255), thickness=2, alpha=0.6)
        self._glow(frame, center, int(50 * self.intensity), (100, 180, 255), strength=0.3)

        cv2.putText(frame, "WATER BREATHING", (center[0] - 95, center[1] - 95),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (140, 210, 255), 2)
        return frame
