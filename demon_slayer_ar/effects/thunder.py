"""Thunder Breathing - yellow lightning trails, branching arcs, rapid flashes, burst."""

from __future__ import annotations

import math
import random
import time

import cv2
import numpy as np

from demon_slayer_ar.effects.base import BaseStyle
from demon_slayer_ar import config


def _branch(start, ang, length, depth, rng, out, width=4):
    if depth <= 0 or length < 6:
        return
    end = (int(start[0] + math.cos(ang) * length),
           int(start[1] + math.sin(ang) * length))
    out.append((start, end, max(1, width)))
    for _ in range(2):
        b_ang = ang + rng.uniform(-1.0, 1.0)
        b_len = length * rng.uniform(0.5, 0.8)
        _branch(end, b_ang, b_len, depth - 1, rng, out, width=max(1, width - 1))


class ThunderStyle(BaseStyle):
    def __init__(self) -> None:
        super().__init__(config.STYLE_THUNDER, "Thunder Breathing", (60, 240, 255))
        self.rng = random.Random()
        self.flash = 0.0
        self.last_fast = 0.0

    def _render(self, frame: np.ndarray, tracker) -> np.ndarray:
        palm = tracker.palm_px(frame.shape)
        if palm is None:
            return frame
        cx, cy = palm
        center = (cx, cy - 20)
        t = time.time()
        h, w = frame.shape[:2]

        # Speed: rapid movement triggers a lightning burst
        speed = float(np.linalg.norm(tracker.velocity))
        burst = speed > 250 and (t - self.last_fast > 0.4)
        if burst:
            self.last_fast = t
            self.flash = 1.0

        overlay = frame.copy()
        self.rng.seed(int(t * 2000) % (2 ** 32))
        lines = []
        for i in range(10):
            ang = -1.6 + (i / 9.0) * 3.2 + self.rng.uniform(-0.4, 0.4)
            length = 90 * self.rng.uniform(0.6, 1.1)
            _branch(center, ang, length, 3, self.rng, lines, width=4)

        flash_intensity = min(1.0, self.flash)
        for start, end, width in lines:
            col = (0, int(255 * flash_intensity + 60), int(255 * (1 - 0.6 * flash_intensity)))
            cv2.line(overlay, start, end, col, width, cv2.LINE_AA)
        cv2.addWeighted(overlay, 0.8, frame, 0.2, 0, frame)

        # Rapid energy flashes
        if self.flash > 0:
            flash_frame = np.full((h, w, 3), int(255 * flash_intensity * 0.35), dtype=np.uint8)
            cv2.addWeighted(flash_frame, flash_intensity * 0.5, frame, 1 - flash_intensity * 0.5, 0, frame)
            self.flash = max(0.0, self.flash - 0.15)

        # Yellow lightning trails from hand
        self.particles.emit(cx, cy, 2, 100, (0, 255, 255), life=0.3, size=3, spread=0.6)
        self.particles.update()
        self.particles.draw(frame)

        self._glow(frame, center, int(60 * self.intensity), (0, 220, 255), strength=0.4)
        cv2.circle(frame, center, 6, (255, 255, 255), -1, cv2.LINE_AA)

        label = "THUNDER BREATHING" + ("  [BURST!]" if burst else "")
        cv2.putText(frame, label, (center[0] - 110, center[1] - 95),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 255), 2)
        return frame
