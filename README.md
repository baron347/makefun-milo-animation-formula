# Scene-Locked: The Milo Animation Formula

Entry for the make.fun competition
**Scene-Locked: The Milo Animation Formula** (`u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d`).

A complete, followable formula a studio could hand to a model: a prompt
template, a workflow, the tool chain with exact settings, and a
scene-by-scene application to **Milo the Orange Cat and the Rain Lantern** —
from the first rainy street to the lantern's glow.

## What it contains

- **Design Bible** — Milo's character lock (stripes, notch, scarf, eye
  colour), the five-colour look lock, the sound-design lock (rain bed,
  lantern hum, one music-box leitmotif), and the lantern prop lock.
- **Master Prompt Template** — the only prompt you ever type, for images and
  video, plus a fixed negative prompt and a seed policy (seed `2401`).
- **Tool Chain + Settings** — 10 steps with exact tools and settings, from
  storyboard to master (`-14 LUFS`).
- **Workflow** — 10 steps with QA gates and a ~6-hour time budget.
- **Scene-by-Scene Application** — 8 scenes, 90 seconds total, each with
  filled prompt slots, camera, sound, and a continuity note.
- **Continuity QA** — a 14-point checklist that proves the locks held.
- **Failure Modes** — symptom → cause → exact fix.

## Run

```bash
python3 main.py
# writes output/milo-animation-formula.md
# (or $MAKEFUN_OUTPUT_DIR/milo-animation-formula.md when set)
```

No network, no randomness, no timestamps — two runs write byte-identical
output (sha256 `a1adc8277ae5873a6aa50462c30f52d567c25197222d9e1182a7e1709bbfc0a0`).

## License

MIT
