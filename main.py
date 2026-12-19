"""Demon Slayer Breathing Style AR Engine - entry point."""

from __future__ import annotations

import cv2

from demon_slayer_ar.pipeline import Pipeline


def main() -> None:
    pipe = Pipeline()
    win = "Demon Slayer - Breathing Style AR Engine"
    cv2.namedWindow(win, cv2.WINDOW_NORMAL)
    print("[demon slayer] Controls:")
    print("  1-4   select breathing style (Water/Flame/Thunder/Sun)")
    print("  + / - adjust effect intensity")
    print("  /     adjust particle density")
    print("  r     toggle recording")
    print("  s     screenshot")
    print("  q/ESC quit")
    try:
        while True:
            frame = pipe.camera.read()
            frame = pipe.process(frame)
            cv2.imshow(win, frame)
            key = cv2.waitKey(1) & 0xFF
            if key in (ord("q"), 27):
                break
            elif key in (ord("1"), ord("2"), ord("3"), ord("4")):
                idx = key - ord("1")
                names = list(pipe.styles.keys())
                if idx < len(names):
                    pipe._switch(names[idx])
                    pipe.ui.style_index = idx
            elif key == ord("+"):
                pipe.ui.intensity = min(2.0, pipe.ui.intensity + 0.2)
            elif key == ord("-"):
                pipe.ui.intensity = max(0.1, pipe.ui.intensity - 0.2)
            elif key == ord("/"):
                pipe.ui.density = min(2.0, pipe.ui.density + 0.2)
            elif key == ord("r"):
                pipe.toggle_record()
                print("[demon slayer] recording:", pipe.ui.recording)
            elif key == ord("s"):
                pipe.screenshot()
                print("[demon slayer] screenshot")
    finally:
        pipe.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
