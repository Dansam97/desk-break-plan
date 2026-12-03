"""Seven-Day Desk-Break Plan — make.fun entry.

Writes one seven-day desk-break plan (five one-minute blocks a day,
no equipment) to the output entry file.
"""

import os

ENTRY_TEXT = """Seven-Day Desk-Break Plan, minute by minute. Each day is 5 one-minute blocks at 10:30, no equipment, everything gentle - stop if anything pinches.
Daily frame: Min 1 stand and roll shoulders x10 (about 40s), then shake arms loose (20s). Min 2 the day's stretch below. Min 3 eyes: gaze 6m away 20s, then slow blinks x15. Min 4 posture: sit tall, chin tuck 5s x6. Min 5 breathing reset: in 4, out 6, x6 (one full minute).
Mon stretch: neck tilt, ear to shoulder, hold 15s/side x2.
Tue stretch: arm across chest, hold 20s/side x2.
Wed stretch: seated spinal twist, hold 20s/side x2.
Thu stretch: wrist circles x12 each way, then palm press 10s.
Fri stretch: shoulder-blade squeeze, hold 5s x10.
Sat stretch: side bend, arm overhead, hold 15s/side x2.
Sun stretch: your week's favourite, done slowest.
One frame all week means no learning curve: just swap the stretch."""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
