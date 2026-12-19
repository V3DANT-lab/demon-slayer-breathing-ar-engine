"""Base class for all breathing styles."""

from __future__ import annotations

import time

import cv2
import numpy as np

from demon_slayer_ar import config
from demon_slayer_ar.particles import ParticleSystem


class BaseStyle:
    def __init__(self, name: str, label: str, color: tuple[int, int, int]) -> None:
        self.name = name
        self.label = label
        self.color = color
        self.active = False
        self.particles = ParticleSystem()
        self.start_time = 0.0
        self.intensity = config.DEFAULT_INTENSITY
        self.density = config.DEFAULT_DENSITY

    def activate(self) -> None:
        self.active = True
        self.start_time = time.time()

    def deactivate(self) -> None:
        self.active = False
        self.particles.clear()

    def set_intensity(self, v: float) -> None:
        self.intensity = max(0.1, min(2.0, v))

    def set_density(self, v: float) -> None:
        self.density = max(0.1, min(2.0, v))

    def update(self, frame: np.ndarray, tracker) -> np.ndarray:
        if not self.active:
            return frame
        return self._render(frame, tracker)

    def _render(self, frame: np.ndarray, tracker) -> np.ndarray:
        raise NotImplementedError

    @staticmethod
    def _glow(frame, center, radius, color, strength=0.5):
        overlay = frame.copy()
        cv2.circle(overlay, center, radius, color, -1, cv2.LINE_AA)
        cv2.addWeighted(overlay, strength, frame, 1 - strength, 0, frame)
        return frame

    @staticmethod
    def _ring(frame, center, radius, color, thickness=2, alpha=0.8):
        overlay = frame.copy()
        cv2.circle(overlay, center, radius, color, thickness, cv2.LINE_AA)
        cv2.addWeighted(overlay, alpha, frame, 1 - alpha, 0, frame)
