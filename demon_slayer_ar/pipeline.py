"""Main pipeline: gesture -> breathing style -> VFX rendering + UI."""

from __future__ import annotations

import os
import time

import cv2

from demon_slayer_ar import config
from demon_slayer_ar.camera import Camera
from demon_slayer_ar.hands import HandTracker, GESTURE_STYLE
from demon_slayer_ar.ui import UI
from demon_slayer_ar.effects.water import WaterStyle
from demon_slayer_ar.effects.flame import FlameStyle
from demon_slayer_ar.effects.thunder import ThunderStyle
from demon_slayer_ar.effects.sun import SunStyle

STYLE_CLASSES = {
    config.STYLE_WATER: WaterStyle,
    config.STYLE_FLAME: FlameStyle,
    config.STYLE_THUNDER: ThunderStyle,
    config.STYLE_SUN: SunStyle,
}


class Pipeline:
    def __init__(self, camera_index=None, width=None, height=None) -> None:
        self.camera = Camera(index=camera_index, width=width, height=height)
        self.tracker = HandTracker()
        self.ui = UI()
        self.styles = {name: cls() for name, cls in STYLE_CLASSES.items()}
        self.active_name = config.STYLE_WATER
        self.styles[self.active_name].activate()
        self._last_gesture_time = 0.0
        self._screenshot_flash = 0
        self._record_writer = None
        self._record_path = "recordings/session.mp4"

    def _switch(self, name: str) -> None:
        if name == self.active_name or name not in self.styles:
            return
        now = time.time()
        if now - self._last_gesture_time < config.GESTURE_COOLDOWN:
            return
        self.styles[self.active_name].deactivate()
        self.active_name = name
        self.styles[name].activate()
        self._last_gesture_time = now

    def _ensure_recorder(self, frame: np.ndarray) -> None:
        if self._record_writer is not None:
            return
        os.makedirs("recordings", exist_ok=True)
        fourcc = cv2.VideoWriter_fourcc(*"mp4v")
        self._record_writer = cv2.VideoWriter(self._record_path, fourcc, 20.0,
                                              (frame.shape[1], frame.shape[0]))

    def process(self, frame: np.ndarray) -> np.ndarray:
        import mediapipe as mp
        mp_hands = mp.solutions.hands
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        with mp_hands.Hands(
            static_image_mode=config.HAND_STATIC_IMAGE_MODE,
            max_num_hands=config.HAND_MAX_NUM_HANDS,
            model_complexity=config.HAND_MODEL_COMPLEXITY,
            min_detection_confidence=config.HAND_MIN_DETECTION_CONFIDENCE,
            min_tracking_confidence=config.HAND_MIN_TRACKING_CONFIDENCE,
        ) as hands:
            results = hands.process(rgb)
        self.tracker.update(results)

        g = self.tracker.current_gesture
        if g in GESTURE_STYLE:
            self._switch(GESTURE_STYLE[g])

        # Apply intensity/density to active style
        eff = self.styles[self.active_name]
        eff.set_intensity(self.ui.intensity)
        eff.set_density(self.ui.density)

        # Render VFX
        frame = eff.update(frame, self.tracker)

        # Draw landmarks
        self.tracker.draw(frame, results)

        # UI
        self.ui.tick()
        frame = self.ui.draw(frame, self.tracker.hand_present, self.tracker.current_gesture,
                             recording=self.ui.recording,
                             screenshot=(self._screenshot_flash > 0))
        if self._screenshot_flash > 0:
            self._screenshot_flash -= 1

        # Recording
        if self.ui.recording:
            self._ensure_recorder(frame)
            self._record_writer.write(frame)
        elif self._record_writer is not None:
            self._record_writer.release()
            self._record_writer = None

        return frame

    def toggle_record(self) -> None:
        self.ui.recording = not self.ui.recording

    def screenshot(self) -> None:
        self._screenshot_flash = 3

    def release(self) -> None:
        if self._record_writer is not None:
            self._record_writer.release()
            self._record_writer = None
        for s in self.styles.values():
            s.deactivate()
        self.camera.release()
