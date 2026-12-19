"""Hand tracking + gesture recognition using MediaPipe."""

from __future__ import annotations

import time
from collections import deque

import cv2
import mediapipe as mp
import numpy as np

from demon_slayer_ar import config

mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils

WRIST = 0
THUMB_TIP, INDEX_TIP, MIDDLE_TIP, RING_TIP, PINKY_TIP = 4, 8, 12, 16, 20
THUMB_IP, INDEX_PIP, MIDDLE_PIP, RING_PIP, PINKY_PIP = 3, 6, 10, 14, 18

GESTURE_STYLE = {
    "water": config.STYLE_WATER,
    "flame": config.STYLE_FLAME,
    "thunder": config.STYLE_THUNDER,
    "sun": config.STYLE_SUN,
}


class HandTracker:
    def __init__(self) -> None:
        self.hands = mp_hands.Hands(
            static_image_mode=config.HAND_STATIC_IMAGE_MODE,
            max_num_hands=config.HAND_MAX_NUM_HANDS,
            model_complexity=config.HAND_MODEL_COMPLEXITY,
            min_detection_confidence=config.HAND_MIN_DETECTION_CONFIDENCE,
            min_tracking_confidence=config.HAND_MIN_TRACKING_CONFIDENCE,
        )
        self.wrist = None
        self.palm_center = None
        self.hand_present = False
        self.velocity = np.array([0.0, 0.0], dtype=np.float32)
        self._prev_wrist = None
        self._prev_time = None
        self.history = deque(maxlen=20)
        self.current_gesture = "none"
        self._last_gesture_time = 0.0
        self.gesture_cooldown = config.GESTURE_COOLDOWN

    def process(self, frame: np.ndarray) -> np.ndarray:
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        rgb.flags.writeable = False
        results = self.hands.process(rgb)
        rgb.flags.writeable = True
        return rgb

    def update(self, results) -> None:
        now = time.time()
        self.hand_present = bool(results.multi_hand_landmarks and results.multi_hand_landmarks[0])
        if not self.hand_present:
            self.wrist = None
            self.palm_center = None
            self._prev_wrist = None
            self._prev_time = None
            self.current_gesture = "none"
            return

        lm = results.multi_hand_landmarks[0].landmark
        wrist = np.array([lm[WRIST].x, lm[WRIST].y], dtype=np.float32)
        self.wrist = wrist
        mcps = [np.array([lm[i].x, lm[i].y], dtype=np.float32) for i in (5, 9, 13, 17)]
        self.palm_center = np.mean(mcps, axis=0)

        self.history.append((wrist, now))
        if self._prev_wrist is not None and self._prev_time is not None:
            dt = max(now - self._prev_time, 1e-3)
            self.velocity = 0.7 * self.velocity + 0.3 * ((wrist - self._prev_wrist) / dt)
        self._prev_wrist = wrist
        self._prev_time = now

        self.current_gesture = self._classify(lm)

    def _classify(self, lm) -> str:
        tips = [THUMB_TIP, INDEX_TIP, MIDDLE_TIP, RING_TIP, PINKY_TIP]
        pips = [THUMB_IP, INDEX_PIP, MIDDLE_PIP, RING_PIP, PINKY_PIP]
        extended = []
        for tip, pip in zip(tips, pips):
            if tip == THUMB_TIP:
                extended.append(lm[tip].x < lm[pip].x)
            else:
                extended.append(lm[tip].y < lm[pip].y)
        index, middle, ring, pinky = extended[1], extended[2], extended[3], extended[4]
        thumb = extended[0]

        # Water: index + middle + ring (three fingers)
        if index and middle and ring and not pinky:
            return "water"
        # Flame: thumb + index + middle (claw)
        if thumb and index and middle and not ring and not pinky:
            return "flame"
        # Thunder: index + pinky (horns) -> fast
        if index and pinky and not middle and not ring:
            return "thunder"
        # Sun: all fingers open
        if all(extended):
            return "sun"
        return "none"

    def draw(self, frame: np.ndarray, results) -> np.ndarray:
        if results.multi_hand_landmarks:
            for hand_lms in results.multi_hand_landmarks:
                mp_drawing.draw_landmarks(
                    frame, hand_lms, mp_hands.HAND_CONNECTIONS,
                    mp_drawing.DrawingSpec(color=(0, 255, 255), thickness=2, circle_radius=2),
                    mp_drawing.DrawingSpec(color=(220, 120, 60), thickness=2),
                )
        h, w = frame.shape[:2]
        if self.wrist is not None:
            cx, cy = int(self.wrist[0] * w), int(self.wrist[1] * h)
            cv2.circle(frame, (cx, cy), 10, (0, 255, 255), -1)
            cv2.putText(frame, self.current_gesture.upper(), (cx + 15, cy - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.8, (220, 120, 60), 2)
        return frame

    def palm_px(self, frame_shape):
        if self.palm_center is None:
            return None
        h, w = frame_shape[:2]
        return int(self.palm_center[0] * w), int(self.palm_center[1] * h)
