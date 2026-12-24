## What it does

Turns a keyboard workflow into a looping GIF. A separate strip below the terminal shows the current step, what to do and which keys to press. The [Agents for Rex demo](https://github.com/junr03/rex-agents/blob/v0.1.0/docs/assets/demo.gif) shows the layout.

## When to reach for it

Type `/gif-tui-demo`, or ask the agent for a TUI walkthrough in a README, release or showcase. It can also revise an existing demo when the action is hard to follow.

## Common questions

**How do viewers know where focus went?**

Keep the client frame in view. For a remote jump, the active pane, tab, session and host tell the story. The caption explains what changed while the keycaps stay clear of those controls.

**What if the demo feels too fast?**

Hold the key across the transition and pause on the destination. The timeline lets you adjust individual holds without recording the interaction again.

## It's working if

- A first-time viewer can repeat the shortcut after watching one loop.
- The captions are clearly separate from the application even at README width.
- A viewer can follow the result and the way back.

## Where it fits

This is a standalone skill for showing a working feature. The [skill instructions](https://github.com/junr03/skills/blob/main/skills/engineering/gif-tui-demo/SKILL.md) include a sample timeline and renderer.
