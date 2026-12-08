#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula.

Design choices:
- One verbatim LOCK block is pasted unchanged into every scene prompt, so
  Milo's design, proportions, markings and wardrobe cannot drift; the
  negative prompt closes the usual drift routes (extra cats, humans,
  wardrobe changes, photorealism).
- Sound is locked the same way: fixed rain level, a named lantern-hum
  pitch, one piano motif at one tempo, no dialogue -- audio continuity
  carries across cuts even when visuals change.
- The template is slots ([LOCK]+[SCENE]+[CAMERA]+[LIGHT]) so a stranger
  only fills the scene slot; camera and light cues are prescribed per
  scene to keep a coherent teal-orange, lantern-key look start to finish.
- Every workflow step carries a concrete tool and number (seed, cref
  weight, denoise, ControlNet strength, fps, resolution, loudness), so
  the formula runs without guessing. Telegraphic style fits the
  1000-character gate while keeping all five judging criteria covered.
"""
import os

ENTRY = """LOCK (verbatim): "Milo, round orange tabby, amber-eyed, cream muzzle/chest/paws, 3 brow stripes, pink nose, teal scarf, brass-bell collar, head:body 1:1.2, 3D Pixar fur, teal-orange grade" NEG: extra cat/human/text, outfit swap, photoreal, morph.
SOUND LOCK: rain -18dB, thunder, lantern hum 220Hz+chime, felt-piano C-E-G-A 72bpm, no dialogue, same mew S2/S6.
TEMPLATE: [LOCK]+[SCENE]+[CAMERA]+[LIGHT 3200K lantern key/blue rain fill]+identical
FLOW: 1 Midjourney --cref milo.png --cw 80 --ar 16:9 --seed 1603;2 SDXL key img2img den .35 CN depth .6 seed1603;3 Kling i2v 5s motion 4 24fps 1080p;4 Topaz 2x den 15;5 Premiere 8f xfade LUT 70% -14 LUFS.
SCENES 5s: S1 street shakes rain off, wide track L>R, cold blue. S2 alley finds glowing lantern, push-in CU, warm spill. S3 downpour shields lantern w/scarf, low angle, gold rim. S4 follows lit puddle reflections, crane-up, gold/teal. S5 porch shelter, hangs lantern, dolly-out, amber. S6 window sleeps curled, glow pulses w/piano, ECU fade."""

assert 900 <= len(ENTRY) <= 1000, len(ENTRY)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
