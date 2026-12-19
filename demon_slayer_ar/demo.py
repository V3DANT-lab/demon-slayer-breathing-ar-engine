"""Headless demo: renders all four breathing styles onto synthetic frames and
writes an MP4 for verification without a webcam."""

from __future__ import annotations

import argparse
import time

import cv2

from demon_slayer_ar.camera import Camera
from demon_slayer_ar.pipeline import Pipeline


def main() -> None:
    ap = argparse.ArgumentParser(description="Demon Slayer AR headless demo")
    ap.add_argument("--seconds", type=int, default=10, help="demo length in seconds")
    ap.add_argument("--output", default="demon_slayer_demo.mp4", help="output mp4 path")
    args = ap.parse_args()

    cam = Camera()  # synthetic if no webcam
    pipe = Pipeline(camera_index=cam.index, width=cam.width, height=cam.height)

    fourcc = cv2.VideoWriter_fourcc(*"mp4v")
    out = cv2.VideoWriter(args.output, fourcc, 20.0, (cam.width, cam.height))

    # Use the pipeline's styles directly
    style_names = list(pipe.styles.keys())
    start = time.time()
    while True:
        elapsed = time.time() - start
        if elapsed >= args.seconds:
            break
        frame = cam.read()
        # Cycle styles automatically
        idx = int(elapsed / (args.seconds / max(len(style_names), 1))) % len(style_names)
        name = style_names[idx]
        if pipe.active_name != name:
            pipe._switch(name)
        frame = pipe.process(frame)
        out.write(frame)
    out.release()
    pipe.release()
    cam.release()
    print(f"[demon slayer] demo written to {args.output}")


if __name__ == "__main__":
    main()
