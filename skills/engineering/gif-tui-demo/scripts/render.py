# /// script
# requires-python = ">=3.10"
# dependencies = ["Pillow>=10.1"]
# ///
"""Compose an annotated looping GIF from a timeline of still captures."""

import argparse
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


def compose(screen, progress, chapter, frame):
    width, height = screen.size
    scale = width / 1200

    def px(value):
        return round(value * scale)

    ink = "#162433"
    canvas = Image.new("RGB", (width, height + px(126)), "#394454")
    canvas.paste(screen, (0, 0))
    draw = ImageDraw.Draw(canvas)

    def box(x, y, w, h, fill, radius=0):
        draw.rounded_rectangle(
            (px(x), height + px(y), px(x + w) - 1, height + px(y + h) - 1),
            radius=px(radius), fill=fill,
        )

    def label(x, y, value, size, limit, color=ink, center=False):
        if not isinstance(value, str) or not value.strip() or not value.isprintable() or not value.isascii():
            raise ValueError(f"Use a single printable ASCII label (Cmd, Down, etc.): {value!r}")
        font = ImageFont.load_default(size=px(size))
        if draw.textlength(value, font=font) > px(limit):
            raise ValueError(f"Shorten this label to fit the demo strip: {value!r}")
        draw.text((px(x), height + px(y)), value, font=font, fill=color,
                  anchor="mm" if center else "lm")

    box(0, 22, 1200, 104, "#f1f5f6", 16)
    label(30, 55, progress, 17, 168, "#376459")
    label(30, 92, chapter, 27, 168)
    box(210, 42, 2, 64, "#c7d3d7")

    # A chord lights up together. In a typed prefix only the last key is new.
    keys = frame.get("keys", [])
    typed = frame.get("typed", "")
    if not isinstance(keys, list) or not isinstance(typed, str) or (keys and typed):
        raise ValueError("Use keys (array) or typed (string) for a frame")
    if typed:
        keys = list(typed)
    if any(not isinstance(key, str) for key in keys):
        raise ValueError("Key names must be strings")
    widths = [max(50, 16 * len(key) + 28) for key in keys]
    left = 1168 - sum(w + 8 for w in widths) + 8
    if typed:
        left = min(left, 828)
    label(242, 74, frame["caption"], 26, left - 266)
    for index, (key, w) in enumerate(zip(keys, widths)):
        active = not typed or index == len(keys) - 1
        box(left, 53, w, 50, "#101722" if active else "#a8b8bc", 9)
        box(left, 48, w, 50, "#163c35" if active else "#dce6e7", 9)
        label(left + w / 2, 73, key, 25, w - 8, "#a0ffd2" if active else ink, center=True)
        left += w + 8
    return canvas.quantize(colors=256, dither=Image.Dither.NONE)


def render(timeline, output):
    if output.suffix.lower() != ".gif":
        raise ValueError("Choose a .gif output path")
    chapters = json.loads(timeline.read_text(encoding="utf-8"))
    if not isinstance(chapters, list) or not chapters:
        raise ValueError("Expected an array of chapters")
    frames, durations = [], []
    size = None
    for number, chapter in enumerate(chapters, 1):
        progress = f"DEMO  {number:02} / {len(chapters):02}"
        if not chapter["frames"]:
            raise ValueError(f"Empty chapter {number}")
        for frame in chapter["frames"]:
            ms = frame["ms"]
            if type(ms) is not int or not 20 <= ms <= 655350 or ms % 10:
                raise ValueError("Use 20 to 655350 ms in multiples of 10")
            capture = timeline.parent / frame["image"]
            if output.resolve() == capture.resolve():
                raise ValueError("Keep source captures separate from the output GIF")
            with Image.open(capture) as screen:
                if screen.width < 640 or (size is not None and screen.size != size):
                    raise ValueError("Use equal-size captures at least 640 pixels wide")
                size = screen.size
                frames.append(compose(screen.convert("RGB"), progress, chapter["chapter"], frame))
            durations.append(ms)
    if len(frames) < 2:
        raise ValueError("A demo needs at least two frames")
    frames[0].save(output, format="GIF", save_all=True, append_images=frames[1:],
                   duration=durations, loop=0, optimize=False)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("timeline", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    try:
        render(args.timeline, args.output)
    except (OSError, KeyError, TypeError, ValueError) as error:
        parser.error(str(error))
