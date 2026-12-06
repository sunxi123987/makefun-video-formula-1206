#!/usr/bin/env python3
"""Best AI Video Formula for Animation -- Lock Character, Sound & Quality.

Writes the formula to /output/entry.txt. Fully deterministic: fixed text,
no timestamps, no randomness, no network.
"""

import os

ENTRY = """TEMPLATE: [Pixar-style 3D, 9:16, 1080x1920, 24fps] [CHAR] [ACTION] [SETTING] [LIGHT] [CAMERA slow push-in] [MOTION 0.3-0.5]. Fill from sheet only.
CHARACTER: Milo, small orange tabby, big green eyes, blue knitted scarf, seed 42, same ref still every scene; reject drift in scarf or eyes.
SOUND: One voice per character: Milo's warm meow, same clip. Rain -18 dB, lantern chime on lighting; piano 72 BPM; dialogue -12 dB, music -20 dB.
WORKFLOW: Lock sheet, seed, ref; write scene prompts; generate in Pika/Kling image-to-video, seed 42; mix sound in CapCut; check Milo, voice, light; regenerate failures, same seed.
SCENES, Milo and the Rain Lantern: 1) Alone in gentle rain, lantern unlit, grey-blue light. 2) Lantern lights warm gold, rain turns to sparkles, piano, chime. 3) Shares light with friends under one umbrella, piano motif, warm meow.
CONSISTENCY: Same sheet, seed, ref, voice clips, piano motif, light grade every scene; last frame of each scene is the next scene's first ref."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
