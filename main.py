#!/usr/bin/env python3
"""Milo Animation Formula — make.fun program/v1 entry.

Writes one deterministic file, `milo-animation-formula.md`, containing the
complete, followable formula for "Milo the Orange Cat and the Rain Lantern":
the prompt template, the workflow, the tool chain with exact settings, and
the scene-by-scene application from the first rainy street to the lantern's
glow. Design, sound and look are locked once in the Design Bible and then
referenced — never re-invented — in every scene.

No network. No randomness. No timestamps. Two runs write byte-identical
output. Respects $MAKEFUN_OUTPUT_DIR (default: ./output).
"""

import os

FORMULA = r"""# Scene-Locked: The Milo Animation Formula

**Film:** *Milo the Orange Cat and the Rain Lantern* — a 90-second animated short
**Logline:** On the rainiest night of the year, a small orange cat follows a
flickering paper lantern through the old town — and learns the light was
waiting for someone to carry it home.
**Runtime:** 90 seconds · 8 scenes · 16:9 · 24 fps · no dialogue (sound-led)

> **How to use this document.** A studio hands this formula to a model (or a
> junior artist) and gets back the same film every time. Section 1 locks the
> cat, the sound and the look once. Section 2 is the only prompt template you
> ever type — every scene is that template with its slots filled. Section 3 is
> the tool chain with exact settings. Section 4 is the pipeline. Section 5
> applies the template scene by scene. Section 6 is the QA gate that proves
> the locks held. Nothing in this document is optional; if a scene contradicts
> Section 1, the scene is wrong, not the bible.

---

## 1. The Design Bible — locked once, referenced everywhere

Everything below is a **lock**: copy it verbatim into every prompt. Never
paraphrase it, never "improve" it mid-film. If two scenes describe Milo
differently, the film is broken.

### 1.1 Milo — the cat (character lock)

- **Species/breed look:** small domestic orange tabby, short fur, round face,
  slightly oversized head (kitten proportions, head ≈ 1/3 of body length).
- **Coat:** warm ginger orange `#E8862E` base, darker marmalade stripes
  `#B95E14` — three stripes across the forehead forming an "M", two stripes
  on each cheek, five dark bands on the tail (count them in every shot).
- **Markings that must never change:** white chest patch shaped like a small
  teardrop; white tip on the tail; pink nose `#E58A8A`; left ear has a small
  V-notch (old scar); right ear intact.
- **Eyes:** large round amber-green eyes, `#7FA650` irises, always with a
  small white catchlight at 10 o'clock.
- **Accessory (story-critical):** a faded red scarf `#A83232`, knotted once at
  the throat, one end always fluttering behind him. The scarf is the visual
  echo of the lantern's glow.
- **Movement signature:** trots with a slight bounce (two-frame squash on
  landing), tail held high with a slow question-mark curl, ears swivel toward
  every new sound before his head turns.
- **Never:** no collar, no bell, no clothes besides the scarf, no blue eyes,
  no long fur, no grey or white body, no human hands touching him.

**Character lock string (paste verbatim into every image/video prompt):**

> `Milo, a small orange tabby cat with short ginger fur #E8862E and dark
> marmalade stripes #B95E14, three forehead stripes forming an M, white
> teardrop chest patch, white tail tip, five dark tail bands, pink nose,
> large amber-green eyes #7FA650 with a catchlight at 10 o'clock, small
> V-notch on the left ear, wearing a faded red scarf #A83232 knotted once at
> the throat, kitten proportions, round face`

### 1.2 The look (visual lock)

- **Palette (only these five, in every scene):** rain blue `#2B3A55`,
  lantern amber `#FFB347`, ginger `#E8862E`, wet asphalt `#1C1F26`,
  warm cream `#F5E6C8` (lantern light on faces/walls only).
- **Lighting rule:** one warm practical light source per shot — the lantern
  (or its reflection). Everything else is cool blue night. Warm:cool ratio
  ≈ 30:70. No second warm source, ever.
- **Lens/camera language:** 35 mm equivalent, shallow depth of field,
  camera at Milo's eye level (30 cm off the ground) unless a scene says
  otherwise. Slow push-ins only (0.5× speed); no handheld shake, no whip
  pans, no drone shots.
- **Texture:** soft film grain (intensity 12%), gentle vignette, wet
  surfaces always reflective (puddles mirror the lantern, never the sky).
- **Style anchor:** painterly 3D, Studio-Ghibli-meets-Pixar softness, clean
  silhouettes readable at thumbnail size.
- **Aspect/frame:** 16:9, 24 fps, 1920×1080 master. Every clip is generated
  at 24 fps and conformed — never 30 fps mixed in.

**Look lock string (paste verbatim into every image/video prompt):**

> `painterly 3D animation, Studio-Ghibli-meets-Pixar softness, night rain,
> palette of rain blue #2B3A55, lantern amber #FFB347, ginger #E8862E, wet
> asphalt #1C1F26 and warm cream #F5E6C8 only, one warm practical light
> source, cool blue ambient, 35mm lens, shallow depth of field, camera at
> cat eye level, soft film grain, wet reflective surfaces, 16:9, 24 fps`

### 1.3 Sound design (audio lock)

- **Rain bed:** constant light-to-medium rain loop, −18 dB, high-passed at
  400 Hz so it never masks the music. Same loop in all 8 scenes — rain is
  the film's room tone and must not change character.
- **Milo's sounds:** soft paw pads on wet stone (short filtered thuds,
  −24 dB), a single curious "mrrp" in Scene 2 only, purr (low 50 Hz rumble,
  −30 dB) in Scene 8 only. No meowing anywhere else.
- **Lantern's sound:** a warm low hum (sine 110 Hz + soft harmonic),
  −30 dB, audible only when the lantern is on screen; it swells +6 dB in
  Scene 6 when the lantern is lit.
- **Music:** one leitmotif — a simple music-box melody in C major, 72 BPM,
  glockenspiel + soft strings. It enters in Scene 3 (first lantern
  flicker), never before. It is the only music; no other theme.
- **Mix rule:** dialogue-free. Loudest element is always the rain bed
  (−18 dB); music peaks at −20 dB; nothing exceeds −12 dB. Final master
  −14 LUFS, true peak −1 dBTP.
- **Silence rule:** 0.8 seconds of near-silence (rain only, −40 dB) right
  before Scene 6's lighting beat — the film holds its breath, then the
  lantern answers.

### 1.4 The lantern (prop lock)

- **Design:** round paper lantern, warm cream paper `#F5E6C8`, bamboo ribs,
  red tassel `#A83232` (same red as Milo's scarf — they belong together),
  amber glow `#FFB347` from inside. Diameter ≈ Milo's head.
- **Behaviour:** flickers when Milo is afraid, steadies when he is brave.
  Its glow is the only light that ever warms Milo's fur.

---
"""

FORMULA += r"""## 2. The Master Prompt Template — the only prompt you ever type

Every image and every video clip in this film is generated from this one
template. Fill the `[slots]`; never rewrite the locked strings.

### 2.1 Image prompt (keyframes / style frames)

```
[CHARACTER LOCK STRING]
[LOOK LOCK STRING]
Scene: [SCENE NAME] — [one-sentence action and emotion]
Setting: [exact location, time of night, weather state]
Composition: [shot size + camera angle + what is in frame]
Light: [lantern position and what it lights; everything else cool blue]
--ar 16:9 --seed [LOCKED SEED, see §3] --style raw
```

### 2.2 Video prompt (motion clips)

```
[CHARACTER LOCK STRING]
[LOOK LOCK STRING]
Motion: [subject action in present tense, one verb chain, e.g. "Milo trots
forward, tail high, scarf fluttering, and stops at the puddle's edge"]
Camera: [slow push-in / static / slow pan left — one move only, 0.5x speed]
Duration: [N] seconds, 24 fps, no cuts within the clip, no camera shake
Sound note: [rain bed + which locked sound enters, e.g. "lantern hum fades in"]
--seed [LOCKED SEED] --motion 4 --consistency high
```

### 2.3 Negative prompt (paste into every generation, unchanged)

```
no collar, no bell, no blue eyes, no long fur, no grey cat, no white cat,
no human, no hands, no text, no watermark, no logo, no second warm light
source, no daylight, no sun, no snow, no drone shot, no shaky camera,
no deformed paws, no extra ears, no extra tail, no blurry face
```

### 2.4 Seed policy (the anti-drift rule)

- **One seed per asset type, for the whole film.** Keyframe seed `MILO-2401`
  (numeric `2401`) for all stills; motion seed `2401` for all clips.
- If a generation drifts (wrong stripes, wrong eye colour), do **not** change
  the seed — re-roll with the same seed and tighten the prompt by adding the
  exact lock phrase that was lost (e.g. "five dark tail bands").
- Changing the seed is the last resort and, if done, the new seed replaces
  the old one for **all** remaining scenes — never mix seeds within a scene.

---

## 3. Tool Chain + Exact Settings

Use these tools in this order. Settings are not suggestions — they are the
formula. A different setting is a different film.

| Step | Tool | Exact settings |
|---|---|---|
| 1. Storyboard | Krita (or paper) | 8 panels, one per scene; Milo drawn from the §1.1 sheet; note lantern position per panel |
| 2. Style frames | Midjourney v6.1 (or SDXL 1.0) | §2.1 template, `--ar 16:9 --seed 2401 --style raw`, chaos 0, stylize 50 |
| 3. Character sheet | Same image tool | 3 views (front / side / back) on one sheet, §1.1 lock string only, seed 2401 |
| 4. Video clips | Runway Gen-4 (primary) / Kling 2.0 (backup) | §2.2 template, 24 fps, 5–10 s clips, motion 4, camera 0.5×, seed 2401, consistency high |
| 5. Upscale/clean | Topaz Video AI | 1080p output, Proteus model, grain preserved (do not denoise to zero) |
| 6. Edit | DaVinci Resolve (free) | 1920×1080 timeline, 24 fps, cuts on action only, 0.4 s cross-dissolve between scenes 4→5 and 7→8 only; hard cuts elsewhere |
| 7. Colour | Resolve Colour page | Lift shadows toward `#2B3A55`, push highlights toward `#FFB347`, saturation 90%, grain 12% |
| 8. Music | Suno / music-box VST (or licensed stock) | C major, 72 BPM, glockenspiel + soft strings, enters Scene 3, peaks −20 dB |
| 9. Sound design | Freesound rain loop + Audacity | Rain bed −18 dB high-pass 400 Hz; paw thuds −24 dB; lantern hum 110 Hz −30 dB; purr −30 dB Scene 8 |
| 10. Master | Resolve Fairlight / Audacity | −14 LUFS, true peak −1 dBTP, export H.264, 1080p, 24 fps |

**Fallback rule:** if a tool is unavailable, replace it with a tool that
accepts the *same* settings (same seed, same aspect, same fps). Never change
the settings to fit a new tool — change the tool to fit the settings.

---

## 4. Workflow — 10 steps, in order, with gates

1. **Lock the bible (§1).** Print §1.1–§1.4. Nothing is generated before
   this is frozen. Any later change to Milo's design restarts the film.
2. **Storyboard (8 panels).** Sketch each scene's key pose + lantern
   position. Gate: can a stranger tell the story from the panels alone?
3. **Character sheet.** Generate the 3-view sheet (§3 step 3). Gate: stripes,
   notch, scarf and eye colour all correct in all three views. If not,
   re-roll same seed until they are.
4. **Style frames.** One keyframe per scene (§2.1). Gate: palette check —
   only the five §1.2 colours appear; warm:cool ≈ 30:70.
5. **Motion clips.** One clip per scene (§2.2), 5–10 s each. Gate: Milo's
   movement signature (§1.1) visible; no morphing paws/ears between frames.
6. **Rough cut.** Assemble clips in Resolve in scene order. Gate: total
   85–95 s; every scene present; no black gaps.
7. **Sound bed.** Lay rain loop first, then lantern hum, then music from
   Scene 3. Gate: rain is the loudest element at every timestamp.
8. **Colour pass.** Apply §3 step 7. Gate: lantern glow is the only warm
   light in every frame (spot-check 3 frames per scene).
9. **Continuity QA (§6).** Run the full checklist. Any fail = fix that scene
   only, same seed, same template.
10. **Master + export.** §3 step 10. Gate: file plays 90 s, 24 fps, audio
    −14 LUFS, no missing scene.

**Time budget (one person, one evening):** bible 30 min, storyboard 45 min,
character sheet 30 min, style frames 60 min, clips 90 min, edit+sound 90 min,
QA 30 min — ≈ 6 hours total.

---
"""

FORMULA += r"""## 5. Scene-by-Scene Application — Milo and the Rain Lantern

Each scene = the §2 template with its slots filled. The locked strings from
§1 are **not** repeated here in full — they are pasted verbatim from §1.1/§1.2
into every prompt. What follows is the slot-fill for each scene, plus the
story, sound and continuity note that makes the scene work.

### Scene 1 — The First Rainy Street (0:00–0:10, 10 s)

- **Beat:** Milo shelters under a shop awning on an empty old-town street.
  Rain hammers the cobbles. He is small, wet, alone — but curious, not sad.
- **Image prompt slots:** Scene: Milo crouched under a striped awning,
  ears forward, watching the rain. Setting: narrow old-town street at night,
  closed shops, puddles, rain. Composition: wide shot, Milo small in the
  lower-right third, street vanishing into blue dark. Light: no lantern yet
  — only cold blue street light and wet reflections.
- **Video prompt slots:** Motion: rain falls steadily, Milo shakes one paw,
  then steps to the awning's edge and looks down the street. Camera: slow
  push-in. Sound note: rain bed only (−18 dB); no music, no hum.
- **Continuity note:** first appearance — the character sheet is the
  reference; count the five tail bands in the keyframe before proceeding.

### Scene 2 — The Puddle (0:10–0:22, 12 s)

- **Beat:** Milo notices his own reflection in a puddle — and, behind it, a
  tiny warm flicker that is not his. He leans closer. His single "mrrp".
- **Image prompt slots:** Scene: Milo leaning over a large puddle, nose
  almost touching the water, eyes wide. Setting: same street, deeper puddle
  under a broken gutter. Composition: low close-up at water level, Milo's
  reflection filling the puddle. Light: a faint amber flicker reflected in
  the puddle — the first warm light in the film.
- **Video prompt slots:** Motion: a raindrop ripples the reflection, Milo
  tilts his head, ears swivel toward the flicker. Camera: static, then slow
  push-in. Sound note: rain bed + one soft "mrrp" + a single distant chime
  (the lantern, −32 dB, barely there).
- **Continuity note:** the flicker must read as a *reflection*, not a second
  light source in the street — warm:cool stays 30:70.

### Scene 3 — Following the Glow (0:22–0:34, 12 s)

- **Beat:** Milo trots after the flicker down the street, scarf fluttering.
  The music-box leitmotif enters — the film starts to hope.
- **Image prompt slots:** Scene: Milo trotting mid-street, tail high in a
  question-mark curl, following a small amber glow ahead. Setting: the street
  bends; laundry lines and paper lanterns (unlit) hang above. Composition:
  tracking shot from behind-side, glow ahead in the upper third. Light: the
  glow leads; Milo's back rim-lit amber, street still blue.
- **Video prompt slots:** Motion: Milo trots forward with the two-frame
  landing bounce, scarf fluttering, and pauses to look up at the glow.
  Camera: slow tracking push-in. Sound note: rain bed + leitmotif enters
  (glockenspiel, −24 dB, rising) + paw thuds.
- **Continuity note:** the glow stays ahead of Milo and never overtakes him;
  his scarf end always points behind him.

### Scene 4 — The Alley Crossing (0:34–0:46, 12 s)

- **Beat:** A bicycle splashes past; Milo darts into a narrow alley. The
  glow is stronger here — it is close. He hesitates at the alley mouth.
- **Image prompt slots:** Scene: Milo frozen mid-step at a dark alley mouth,
  one paw raised, ears swivelled toward the glow inside. Setting: alley
  between two old houses, hanging wires, a bicycle wheel passing in the
  foreground blur. Composition: medium shot, Milo left third, alley dark
  centre, glow deep inside. Light: glow from inside the alley, cool blue
  from the street behind.
- **Video prompt slots:** Motion: bicycle wheel splashes through a puddle in
  the foreground, Milo flinches, then creeps one step into the alley.
  Camera: static. Sound note: rain bed + splash (one beat, −20 dB) +
  leitmotif continues + lantern hum begins faintly (−32 dB).
- **Continuity note:** the bicycle is the only moving object besides Milo —
  no people, no other animals, ever.

### Scene 5 — The Lantern Shop (0:46–0:58, 12 s)

- **Beat:** The alley opens into a tiny lantern shop. Dozens of unlit paper
  lanterns hang like fruit. One lantern — round, cream, red tassel — glows
  alone on the lowest hook, at Milo's eye level. It is waiting.
- **Image prompt slots:** Scene: Milo sitting before a wall of hanging paper
  lanterns, staring up at the one glowing lantern at his eye level. Setting:
  tiny lantern shop, wooden beams, unlit lanterns everywhere. Composition:
  wide shot, Milo small centre-bottom, lantern wall filling the frame. Light:
  the one lantern is the only warm source; unlit lanterns stay blue-grey.
- **Video prompt slots:** Motion: the glowing lantern sways gently, Milo
  rises on his hind legs and reaches one paw toward it. Camera: slow
  push-in toward the lantern. Sound note: rain bed softens (−22 dB, we are
  indoors) + lantern hum clearer (−28 dB) + leitmotif warm.
- **Continuity note:** the glowing lantern matches the §1.4 prop lock exactly
  (cream paper, bamboo ribs, red tassel, Milo-head-sized). The unlit lanterns
  must not glow — check every frame.

### Scene 6 — Lighting the Lantern (0:58–1:10, 12 s)

- **Beat:** Milo touches the lantern with his nose. 0.8 seconds of
  near-silence. Then the lantern flares — warm light floods the shop, the
  alley, Milo's fur — and every unlit lantern catches the light, one by one.
- **Image prompt slots:** Scene: Milo touching the round paper lantern with
  his nose, light flaring outward. Setting: same shop, light blooming.
  Composition: close-up, Milo's face lit amber for the first time, lantern
  centre frame. Light: the lantern is now the brightest thing in the film —
  warm light spills onto Milo, the walls, the other lanterns.
- **Video prompt slots:** Motion: Milo's nose touches the lantern, a beat of
  stillness, then the glow swells and spreads to the neighbouring lanterns.
  Camera: static, then very slow push-in. Sound note: 0.8 s near-silence
  (rain only, −40 dB), then lantern hum swells +6 dB and the leitmotif
  blooms to full.
- **Continuity note:** this is the film's only lighting change — the
  warm:cool ratio flips to 70:30 here and stays warm until the end. Milo's
  fur must read ginger `#E8862E`, not yellow, under the amber light.

### Scene 7 — The Lantern's Glow (1:10–1:22, 12 s)

- **Beat:** Milo carries the lantern by its tassel through the rain. The
  street that was cold and blue is now warm wherever he walks. Puddles
  mirror amber now, not blue.
- **Image prompt slots:** Scene: Milo walking down the rainy street carrying
  the glowing lantern by its red tassel, light pooling around his paws.
  Setting: same street as Scene 1, transformed — windows warm, puddles amber.
  Composition: wide shot mirroring Scene 1's framing, Milo now centre frame
  and lit. Light: the lantern lights Milo and the street around him; distant
  background stays blue.
- **Video prompt slots:** Motion: Milo walks steadily, lantern swinging
  gently, its light rippling across the puddles. Camera: slow tracking
  push-in. Sound note: rain bed + lantern hum + leitmotif at full warmth +
  paw thuds.
- **Continuity note:** direct visual rhyme with Scene 1 — same street, same
  framing, opposite light. If the two scenes do not rhyme, re-shoot Scene 7.

### Scene 8 — Home (1:22–1:30, 8 s)

- **Beat:** Milo reaches a small door with a warm window. He sets the lantern
  on the step, curls beside it, and purrs. The rain softens. The lantern
  glows steady. The film ends on the glow — not on the cat.
- **Image prompt slots:** Scene: Milo curled asleep beside the glowing
  lantern on a doorstep, scarf tucked under his chin. Setting: small house
  door, warm window, rain easing. Composition: close wide shot, lantern and
  Milo centre, door frame around them. Light: lantern glow, warm and steady.
- **Video prompt slots:** Motion: Milo's breathing slows, his tail curls
  around the lantern's base, the lantern's glow steadies to a calm pulse.
  Camera: slow push-in, ending on the lantern's glow. Sound note: rain bed
  fades to −26 dB + purr (50 Hz, −30 dB) + leitmotif resolves to its final
  note, then rain only.
- **Continuity note:** final frame must contain all five palette colours and
  every lock — Milo's stripes, notch, scarf, the lantern, the rain. This
  frame is the poster.

---

## 6. Continuity QA — the gate that proves the locks held

Run this checklist on the rough cut before mastering. Any "no" sends that
scene back to §4 step 9 (same seed, same template — never a new design).

| # | Check | Pass when |
|---|---|---|
| 1 | Milo's stripes | "M" forehead, 2 cheek stripes, 5 tail bands in every scene |
| 2 | Milo's eyes | Amber-green `#7FA650` with 10 o'clock catchlight, every close-up |
| 3 | The notch | V-notch on the left ear visible in at least one shot per scene |
| 4 | The scarf | Faded red `#A83232`, knotted once, fluttering end, every scene |
| 5 | Palette | Only the five §1.2 colours; no stray colour in any frame |
| 6 | One warm light | Lantern (or its reflection) is the only warm source per shot |
| 7 | Lantern prop | Cream paper, bamboo ribs, red tassel, Milo-head-sized, every scene it appears |
| 8 | Rain bed | Same rain loop, −18 dB, in all 8 scenes |
| 9 | Music entry | Leitmotif enters in Scene 3 and never before |
| 10 | Silence beat | 0.8 s near-silence before Scene 6's lighting |
| 11 | Frame rate | Every clip 24 fps; no 30 fps clip anywhere |
| 12 | Scene rhyme | Scenes 1 and 7 share framing; Scene 8 ends on the lantern's glow |
| 13 | No forbidden | No collar, bell, human, hand, text, watermark, daylight, second warm light |
| 14 | Runtime | Total 85–95 s; all 8 scenes present in order |

---

## 7. Failure Modes — what goes wrong and the exact fix

| Symptom | Cause | Fix (do this, nothing else) |
|---|---|---|
| Milo's stripes change between scenes | Lock string paraphrased | Re-paste the §1.1 lock string verbatim; re-roll same seed |
| Eyes turn blue or brown | Model drifted off the lock | Add "amber-green eyes #7FA650 with a catchlight at 10 o'clock" as the first phrase after the character lock |
| A second warm light appears | Prompt mentioned "street lamp" or "window light" | Delete the warm noun; re-roll same seed |
| The lantern glows in Scene 1 | Model anticipated the story | Add "no lantern yet — only cold blue street light" to Scene 1's Light slot |
| Music starts in Scene 1 | Editor placed the track at 0:00 | Move the leitmotif's first note to 0:22 (Scene 3); re-check §6 #9 |
| Clips look like different films | Seeds mixed across scenes | Regenerate the drifting scene with seed 2401 and the §2 template |
| Paws/ears morph mid-clip | Motion setting too high | Lower motion to 3 for that clip; keep camera move at 0.5× |
| The film feels rushed | Clips cut under 5 s | Extend each clip to its full §5 duration; cuts on action only |

---

## 8. One-Page Cheat Sheet (print this)

1. **Cat:** orange tabby, "M" forehead, white teardrop chest, white tail tip,
   5 tail bands, pink nose, amber-green eyes, V-notch left ear, red scarf.
2. **Look:** 5 colours only; one warm light (the lantern); 35 mm; cat eye
   level; 16:9; 24 fps; grain 12%.
3. **Sound:** rain −18 dB always; music-box leitmotif from Scene 3; lantern
   hum 110 Hz; 0.8 s silence before Scene 6.
4. **Prompt:** §2 template + §1 lock strings + §2.3 negative prompt, seed
   2401, every time.
5. **Scenes:** 1 street → 2 puddle → 3 follow the glow → 4 alley → 5 shop →
   6 light it → 7 carry it home → 8 sleep by the glow.
6. **Gate:** §6 checklist — 14 checks, all green, before export.

*End of formula. A studio that follows this document shot for shot gets the
same film: Milo the Orange Cat and the Rain Lantern, 90 seconds, scene-locked.*
"""


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(here, "output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "milo-animation-formula.md")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(FORMULA)
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
