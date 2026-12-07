"""Entry program for make.fun bounty
u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.

Writes a compact, repeatable formula for AI animation video -- prompt
template, workflow, tool chain, exact settings, and the three locks
(character, sound, visual quality) -- applied scene by scene to
"Milo the Orange Cat and the Rain Lantern", to entry.txt.

The sealed gate requires entry.txt to be UTF-8 text of 1 to 1000
characters, so the text below is kept at 996 characters plus one
trailing newline.
"""

import os

ENTRY = (
    'TEMPLATE: "[STYLE] [CHARACTER] [ACTION] [CAMERA] [LIGHT]. '
    "seed 424242, 9:16, 24fps, motion 5.\"\n"
    "WORKFLOW: sheet \u2192 hero still (locked ref) \u2192 same template+seed "
    "per scene \u2192 reject drift, regenerate \u2192 voice/SFX/music \u2192 cut.\n"
    "TOOLS: image-to-video gen; TTS, one voice ID/character; DAW mix.\n"
    "CHARACTER: sheet (look, colours, clothes) + seed 424242 + hero still "
    "in EVERY prompt; check eyes/scarf.\n"
    "SOUND: one voice ID/character; rain loop -18dB; piano 72BPM, "
    "C-major loop; dialogue -12dB, music -24dB.\n"
    "QUALITY: 1080x1920, 24fps, style line in every prompt, motion 5, "
    "5s clips, slow push-in only.\n"
    "MILO \u2014 THE RAIN LANTERN, Pixar 3D, warm light:\n"
    "S1: Milo, orange tabby, big green eyes, blue knitted scarf, walks "
    "alone in rain, lantern unlit; rain, low piano.\n"
    "S2: Lantern glows gold, rain turns to sparkles; Milo meows, same "
    "voice; music swells.\n"
    "S3: Milo shares light with two friends under one big umbrella; "
    "piano resolves.\n"
    "CARRY-OVER: next scene starts from last frame + same sheet, seed, "
    "voice, style line."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = ENTRY + "\n"
    # Gate: entry.txt must be UTF-8 text of 1 to 1000 characters, not
    # only whitespace. Fail loudly here instead of shipping an entry
    # the sealed scorer would refuse.
    if not 1 <= len(text) <= 1000 or not text.strip():
        raise ValueError(
            "entry.txt would be %d characters; gate requires 1-1000"
            % len(text)
        )
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    # Read back and verify: what landed on disk must be byte-identical
    # to what was written, so a double-run comparison can trust it.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != text:
        raise ValueError("entry.txt read-back differs from written text")


if __name__ == "__main__":
    main()
