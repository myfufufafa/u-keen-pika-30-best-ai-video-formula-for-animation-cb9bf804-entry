#!/usr/bin/env python3
"""Best AI Video Formula for Animation -- Lock Character, Sound & Quality.

Writes the repeatable formula (Pika 2.2 Ingredients-to-Video +
ElevenLabs + CapCut, applied to Milo the Orange Cat and the Rain
Lantern) to /output/entry.txt. Deterministic: one fixed text, no
randomness, no network, no input besides this file.
"""
import os

ENTRY = """LOCKS: Pika 2.2 Ingredients-to-Video + ElevenLabs + CapCut. Character: Milo sheet (small orange tabby, big green eyes, blue knitted scarf) + seed 421337 + same ref images (Milo, lantern, umbrella) in every scene, up to 10 ingredients. Sound: one ElevenLabs voice ID per character (Milo warm meow) + soft-rain SFX + piano 72bpm, one music track. Quality: 1080p, 9:16, 24fps, Pixar-style 3D, soft warm lighting, motion 5/10, 10s/scene.
TEMPLATE: "[Milo sheet], seed 421337, [action], [setting], Pixar-style 3D, soft warm light, 1080p 9:16 24fps, motion 5/10, rain + piano 72bpm."
WORKFLOW: 1 lock sheet+refs 2 set seed 421337 3 generate scene 4 ElevenLabs voice 5 CapCut sync, grade, export.
S1: Milo walks alone through gentle rain, lantern unlit. S2: lantern lights warm gold, rain turns to sparkles. S3: Milo shares the light with friends under one big umbrella.
HANDOFF: last frame of a scene = first frame + refs of the next; if Milo drifts, regen the scene, never tweak the prompt."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
