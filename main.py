#!/usr/bin/env python3
"""Best AI Video Formula for Animation - Lock Character, Sound & Quality.

Writes one compact, repeatable formula to $MAKEFUN_OUTPUT_DIR/entry.txt:
a prompt template, workflow, tool chain and exact settings that lock one
character, one sound and one look across every scene, applied scene by
scene to Milo the Orange Cat and the Rain Lantern. Deterministic, offline,
no network, no secrets.
"""

import os
import sys

# Gate (competition.yaml): /output/entry.txt must be UTF-8 text of
# 1 to 1000 characters, not only white space. The byte gate is the same
# bound applied to the UTF-8 encoding, so a multibyte-heavy entry that
# fits the char count cannot slip past the gate.
MIN_CHARS = 1
MAX_CHARS = 1000
MAX_BYTES = 1000

# Entry, built from named parts so every lock stays explicit.
HEADER = "LOCK-3 FORMULA"
CHAR = (
    "Character: one sheet - 'Milo, small orange tabby, big green eyes, "
    "blue knitted scarf' - pasted verbatim + seed 42 + same reference "
    "image in every scene prompt."
)
SOUND = (
    "Sound: one voice per character (Milo: warm soft meow, voice M-01); "
    "soft rain SFX throughout; gentle piano motif in C major; same mix."
)
LOOK = (
    "Look: 9:16, 24fps, Pixar-style 3D, soft warm light, motion 0.3, "
    "slow push-in."
)
TEMPLATE = "Template: '[STYLE] [SHEET] seed 42, [ACTION], [LIGHT], [SOUND]'."
WORKFLOW = (
    "Workflow: 1) lock sheet + seed; 2) still for scene 1, approve; "
    "3) animate 4s; 4) repeat same sheet/seed; 5) stitch, check first "
    "vs last frame."
)
TOOLS = (
    "Tools: Midjourney stills, Runway Gen-4 motion, ElevenLabs voice, "
    "CapCut edit."
)
MILO = (
    "Milo: S1 rain walk, lantern unlit; S2 lantern gold, rain turns to "
    "sparkles, piano swells; S3 friends share light under one umbrella, "
    "meow + motif."
)
CARRY = (
    "Carry: same sheet, seed, ref image, voice ID, LUT and motion 0.3 "
    "every scene; if Milo drifts, regenerate from the approved still, "
    "never from text alone."
)


def build_entry():
    """Assemble the single entry text from its named parts."""
    parts = [HEADER, CHAR, SOUND, LOOK, TEMPLATE, WORKFLOW, TOOLS, MILO, CARRY]
    return " ".join(parts)


def validate(entry):
    """Enforce the gate: non-blank text, 1-1000 chars, valid UTF-8."""
    if not isinstance(entry, str):
        raise ValueError("entry must be str")
    if entry != entry.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if not (MIN_CHARS <= len(entry) <= MAX_CHARS):
        raise ValueError(
            f"entry is {len(entry)} chars, gate is {MIN_CHARS}-{MAX_CHARS}"
        )
    encoded = entry.encode("utf-8")  # must round-trip as UTF-8
    if len(encoded) > MAX_BYTES:
        raise ValueError(
            f"entry is {len(encoded)} UTF-8 bytes, gate is {MAX_BYTES}"
        )
    # The brief wants all three locks named, plus the Milo example.
    for token in ("Character:", "Sound:", "Look:", "Milo:", "seed 42"):
        if token not in entry:
            raise ValueError(f"entry must name {token}")
    # The formula is only usable if every structural element is present:
    # the prompt template with all five placeholders, and the workflow,
    # tool chain and carry-over sections that apply it scene by scene.
    for token in (
        "Template:",
        "[STYLE]",
        "[SHEET]",
        "[ACTION]",
        "[LIGHT]",
        "[SOUND]",
        "Workflow:",
        "Tools:",
        "Carry:",
    ):
        if token not in entry:
            raise ValueError(f"entry must include formula element {token}")
    return entry


def main():
    entry = validate(build_entry())
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(entry + "\n")
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
