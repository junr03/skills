---
name: gif-tui-demo
description: Create or revise a looping GIF that demonstrates keyboard interactions in a terminal UI, with visible keystrokes, readable pauses and a navigation strip separate from the app. Use for TUI walkthroughs in READMEs, release notes and showcases.
---

# GIF TUI demo

Make each interaction easy to follow on mute. A viewer should be able to repeat it and distinguish the real controls from the explanation.

## Capture the interaction

1. Choose a short path with visible consequences. Map each action to its key, starting state, resulting state and a check that proves it happened. For navigation, check the actual focused target and the route back.
2. Use an isolated session and sample data. Record only the intended inputs. Inspect every frame for private paths, hostnames, prompts, tokens and notifications.
3. Keep the full relevant client in view at a fixed size. A jump across panes, tabs, sessions or hosts needs the surrounding context and active focus indicator. For a single list, keep the selection and filter visible.
4. Capture clean, opaque PNGs before and after each action. Wait for state changes instead of relying on sleeps. If you reconstruct the client around real captures or simulate reports, say which parts are illustrative in the delivery and any public caption.

## Direct the viewer

- Keep the application unobstructed. Leave a visible gap below the client, then use a contrasting strip with a demo step counter, short chapter name, one action caption and keycaps. Keep this layout stable across frames.
- Show the key on the starting frame for about 1 second. Carry it through the change for 0.5 to 0.8 seconds. Remove it and hold the result for about 2 seconds. Give a new screen more time than a one-row move.
- Light all keys of a shortcut together. For typed sequences, add one character per frame at roughly 300 to 500 ms and highlight only the newest key. Use the product's configured shortcuts.
- Return to a recognizable starting state before looping. Show the reset keys if the viewer needs them. Cut repetitive steps before speeding up the useful ones.

## Render

Use [scripts/render.py](scripts/render.py) with a JSON timeline. Paths resolve relative to that file. Each chapter groups one or more frames. Use `keys` for simultaneous keys, `typed` for the prefix entered so far, or omit both for a reading pause. Repeat a capture to vary just its annotation. To type a filter, use successive frames with `"typed": "/"`, `"typed": "/a"`, then `"typed": "/ab"` and the corresponding screenshots.

```json
[
  {"chapter": "Open", "frames": [
    {"image": "list.png", "caption": "Open the selected task", "keys": ["Enter"], "ms": 1100},
    {"image": "task.png", "caption": "Task details", "keys": ["Enter"], "ms": 600},
    {"image": "task.png", "caption": "Task details", "ms": 2000}
  ]},
  {"chapter": "Return", "frames": [
    {"image": "task.png", "caption": "Return to the list", "keys": ["Cmd", "Shift", "A"], "ms": 1200},
    {"image": "list.png", "caption": "Back at the same row", "ms": 1600}
  ]}
]
```

Run from the skill directory with absolute paths to your scratch files.

```sh
uv run scripts/render.py /path/to/timeline.json /path/to/demo.gif
```

Alternatively use Python 3.10+ with Pillow 10.1+. The helper expects equal-size captures at least 640 pixels wide (try 1200), printable ASCII annotations and durations in multiples of 10 ms. Use names like `Down` and `Space`. The captured UI can use any script. Keep the timeline in scratch space for revisions.

## Check the encoded GIF

- Play the loop at its intended display width. Check the first frame, the longest chord, typing, every destination and the loop boundary. Fix clipped labels, jumpy framing, palette flicker and unreadable holds.
- Verify dimensions, duration, loop and byte size. For smaller files, crop irrelevant margins consistently or reduce the canvas before cutting reading time.
- Deliver the GIF with concise alt text describing the interaction. When embedding it in docs, use a relative path and offer a static alternative when available.
