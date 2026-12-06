#!/usr/bin/env python3
"""Best AI Video Formula for Animation — Lock Character, Sound & Quality.

Writes the winning formula (candidate #1: Pika 2.2 Ingredients-to-Video +
ElevenLabs + CapCut) to /output/entry.txt. Deterministic: same bytes every run.
Gate: /output/entry.txt must be UTF-8 text of 1-1000 characters.
"""

import os

ENTRY = """MILO LOCK FORMULA - Pika 2.2 + ElevenLabs + CapCut
LOCKS (every scene): CHARACTER: sheet "Milo: small orange tabby, big green eyes, blue knitted scarf" + seed 421337 + Ingredients refs [milo.png, lantern.png, umbrella.png]. SOUND: ElevenLabs Milo=warm-meow-V1, friends=V2; rain loop + piano 72bpm, one track. QUALITY: 9:16, 1080p, 24fps, Pixar-3D, soft warm light, motion 5/10, neg "blur, extra limbs, style drift".
TEMPLATE: "[CHARACTER], [ACTION], [SETTING], Pixar-style 3D, soft warm lighting, 9:16, 24fps, seed 421337" + same Ingredients.
WORKFLOW: 1) lock sheet+refs+voices 2) gen S1 3) add SFX+voice 4) last frame → next scene first frame 5) QC: face/seed/voice match, else regen same seed.
S1: Milo walks alone in gentle rain, lantern unlit. S2: lantern glows warm gold, rain turns to sparkles. S3: Milo shares the light with friends under one umbrella.
HANDOFF: every scene starts from the previous last frame; same seed, refs, voice IDs. Drift = regen, never tweak the prompt.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
