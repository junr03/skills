"""Run with uv run --with pillow python scripts/tests/test_gif_tui_demo.py."""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from PIL import Image

RENDER = Path(__file__).resolve().parents[2] / "skills/engineering/gif-tui-demo/scripts/render.py"


class DemoTest(unittest.TestCase):
    def test_keeps_keys_below_the_capture_and_preserves_timing(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            screen = Image.new("RGB", (1200, 400), "navy")
            screen.save(root / "screen.png")
            frames = [
                dict(image="screen.png", caption="Find a task", typed="/a", ms=400),
                dict(image="screen.png", caption="Open task", keys=["Ctrl", "O"], ms=1100),
                dict(image="screen.png", caption="Task details", ms=2000),
            ]
            timeline = root / "timeline.json"
            timeline.write_text(json.dumps([dict(chapter="Search", frames=frames)]))
            output = root / "demo.gif"
            subprocess.run([sys.executable, RENDER, timeline, output], check=True)
            with Image.open(output) as gif:
                self.assertEqual(gif.info["loop"], 0)
                self.assertEqual(gif.n_frames, len(frames))
                self.assertGreater(gif.height, screen.height)
                for index, frame in enumerate(frames):
                    gif.seek(index)
                    self.assertEqual(gif.info["duration"], frame["ms"])
                    self.assertEqual(gif.convert("RGB").crop((0, 0, *screen.size)).tobytes(), screen.tobytes())
                # Two typed keys, two simultaneous keys, then no keys.
                colors = []
                for index in range(3):
                    gif.seek(index)
                    strip = gif.convert("RGB").crop((815, screen.height, gif.width, gif.height))
                    colors.append({rgb for _, rgb in strip.getcolors(256)})
                active, previous = (22, 60, 53), (220, 230, 231)
                self.assertIn(previous, colors[0])
                self.assertIn(active, colors[0])
                self.assertIn(active, colors[1])
                self.assertNotIn(previous, colors[1])
                self.assertNotIn(active, colors[2])


if __name__ == "__main__":
    unittest.main()
