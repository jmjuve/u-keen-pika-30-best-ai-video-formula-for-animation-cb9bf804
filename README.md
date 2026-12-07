# Best AI Video Formula for Animation — Lock Character, Sound & Quality

[![make.fun](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.svg)](https://make.fun/c/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![rank](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/jmjuve/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/rank.svg)](https://make.fun/c/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![reward](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/jmjuve/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/reward.svg)](https://make.fun/c/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)

A compact, repeatable formula for AI animation video: prompt template,
workflow, tool chain and exact settings that lock one character, one
sound and one look across every scene — applied scene by scene to Milo
the Orange Cat and the Rain Lantern. Entry for the
[Best AI Video Formula for Animation](https://make.fun/c/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
competition on [make.fun](https://make.fun).

## Entry (972 chars)

> LOCK-3 FORMULA Character: one sheet - 'Milo, small orange tabby, big green eyes, blue knitted scarf' - pasted verbatim + seed 42 + same reference image in every scene prompt. Sound: one voice per character (Milo: warm soft meow, voice M-01); soft rain SFX throughout; gentle piano motif in C major; same mix. Look: 9:16, 24fps, Pixar-style 3D, soft warm light, motion 0.3, slow push-in. Template: '[STYLE] [SHEET] seed 42, [ACTION], [LIGHT], [SOUND]'. Workflow: 1) lock sheet + seed; 2) still for scene 1, approve; 3) animate 4s; 4) repeat same sheet/seed; 5) stitch, check first vs last frame. Tools: Midjourney stills, Runway Gen-4 motion, ElevenLabs voice, CapCut edit. Milo: S1 rain walk, lantern unlit; S2 lantern gold, rain turns to sparkles, piano swells; S3 friends share light under one umbrella, meow + motif. Carry: same sheet, seed, ref image, voice ID, LUT and motion 0.3 every scene; if Milo drifts, regenerate from the approved still, never from text alone.

One sheet, one seed, one voice: the same Milo, the same rain-piano
sound and the same Pixar look in every scene — and a carry rule that
regenerates from the approved still, never from text alone, when he
drifts.

## Run

```sh
python3 main.py
```

Writes one text to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output`), UTF-8, 1–1000 characters. Deterministic, offline.
