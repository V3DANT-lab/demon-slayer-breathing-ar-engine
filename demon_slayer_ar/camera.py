"""Camera capture wrapper with graceful fallback to a synthetic demo frame."""

from __future__ import annotations

import cv2
import numpy as np

from demon_slayer_ar import config


class Camera:
    def __init__(self, index: int | None = None,
                 width: int | None = None,
                 height: int | None = None) -> None:
        self.index = config.CAMERA_INDEX if index is None else index
        self.width = config.FRAME_WIDTH if width is None else width
        self.height = config.FRAME_HEIGHT if height is None else height
        self.cap = None
        self._synthetic = False
        self._frame_counter = 0
        self._open()

    def _open(self) -> None:
        self.cap = cv2.VideoCapture(self.index)
        if self.cap is None or not self.cap.isOpened():
            self._synthetic = True
            self.cap = None
            return
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, self.width)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, self.height)

    def read(self) -> np.ndarray:
        if self._synthetic:
            self._frame_counter += 1
            frame = np.zeros((self.height, self.width, 3), dtype=np.uint8)
            t = self._frame_counter * 0.02
            yy, xx = np.mgrid[0:self.height:8, 0:self.width:8]
            b = (20 + 30 * np.sin(t + xx * 0.001)).astype(np.uint8)
            g = (20 + 30 * np.cos(t + yy * 0.001)).astype(np.uint8)
            frame[0:self.height:8, 0:self.width:8] = np.stack([b, g, np.full_like(b, 30)], axis=-1)
            frame = cv2.resize(frame, (self.width, self.height), interpolation=cv2.INTER_NEAREST)
            cv2.putText(frame, "DEMO MODE - no webcam detected", (30, 60),
                        cv2.FONT_HERSHEY_SIMPLEX, 1.0, (0, 0, 255), 2)
            return frame
        ok, frame = self.cap.read()
        if not ok or frame is None:
            return np.zeros((self.height, self.width, 3), dtype=np.uint8)
        if config.FLIP_HORIZONTAL:
            frame = cv2.flip(frame, 1)
        return frame

    def release(self) -> None:
        if self.cap is not None:
            self.cap.release()
            self.cap = None
