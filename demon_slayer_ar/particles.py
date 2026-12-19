"""Procedural particle system for elemental effects."""

from __future__ import annotations

import math
import random
from dataclasses import dataclass

import cv2
import numpy as np


@dataclass
class Particle:
    x: float
    y: float
    vx: float
    vy: float
    life: float
    max_life: float
    size: float
    color: tuple[int, int, int]
    gravity: float = 0.0

    @property
    def age(self) -> float:
        return 1.0 - (self.life / self.max_life)

    def update(self, dt: float = 1.0) -> None:
        self.x += self.vx * dt
        self.y += self.vy * dt
        self.vy += self.gravity * dt
        self.life -= dt

    def draw(self, frame: np.ndarray) -> None:
        if self.life <= 0:
            return
        alpha = self.life / self.max_life
        size = max(1, int(self.size * (0.4 + 0.6 * alpha)))
        x, y = int(self.x), int(self.y)
        if 0 <= x < frame.shape[1] and 0 <= y < frame.shape[0]:
            color = tuple(int(c * alpha) for c in self.color)
            cv2.circle(frame, (x, y), size, color, -1, cv2.LINE_AA)


class ParticleSystem:
    def __init__(self) -> None:
        self.particles: list[Particle] = []

    def emit(self, x, y, count, speed, color, life, size, spread=1.0, gravity=0.0):
        for _ in range(count):
            ang = random.uniform(0, 2 * math.pi)
            spd = speed * random.uniform(0.4, 1.0) * spread
            self.particles.append(Particle(
                x=x, y=y,
                vx=math.cos(ang) * spd, vy=math.sin(ang) * spd,
                life=life * random.uniform(0.6, 1.2),
                max_life=life,
                size=size * random.uniform(0.6, 1.2),
                color=color, gravity=gravity,
            ))

    def update(self, dt: float = 1.0) -> None:
        for p in self.particles:
            p.update(dt)
        self.particles = [p for p in self.particles if p.life > 0]

    def draw(self, frame: np.ndarray) -> None:
        for p in self.particles:
            p.draw(frame)

    def clear(self) -> None:
        self.particles.clear()
