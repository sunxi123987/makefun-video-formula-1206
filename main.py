#!/usr/bin/env python3
"""Best AI Video Formula for Animation -- Lock Character, Sound & Quality (v2).

Writes the formula to /output/entry.txt. Fully deterministic: fixed text,
no timestamps, no randomness, no network.
"""

import os

ENTRY = """TEMPLATE: "REF milo.png, seed 42: [Milo, small orange tabby, big green eyes, blue knitted scarf] [ACTION], [SETTING], Pixar 3D, 9:16, 1080x1920, 24fps, push-in, motion 0.4, warm light." Paste sheet, never retype Milo.
CHARACTER: Sheet milo.png: front, side, 3 expressions; seed 42 in every prompt. Check stills vs sheet; regenerate on scarf/eye drift.
SOUND: Milo=ElevenLabs voice milo_warm_01 (warm meow). Rain -18dB, piano 72bpm C major, 4-note motif, chime on lighting; voice -12dB, music -20dB, duck 6dB.
WORKFLOW: 1 sheet+seed+ref 2 Midjourney stills 3 Kling image-to-video, seed 42 4 voice+SFX+score in CapCut 5 check vs sheet 6 grade, export H.264.
SCENES: S1 Milo walks alone in gentle rain, lantern unlit, grey-blue. S2 lantern lights warm gold, rain turns to sparkles, chime, piano rises. S3 Milo shares light with friends under one umbrella, motif resolves, warm meow.
CARRY: Same sheet, seed, ref, voice, motif, grade every scene; each scene's last frame is the next scene's first frame."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
