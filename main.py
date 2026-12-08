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

ENTRY = """LOCK verbatim "Milo, round orange tabby, amber eyes, cream muzzle/chest/paws/tail-tip, 3 brow stripes, pink nose, teal scarf knot-left, bell collar, head:body 1:1.2, Pixar fur, teal-orange grade" NEG: extra cat/human, stripe/scarf-side/outfit swap, morph, photoreal.
SOUND: rain -18dB, thunder S3 only, lantern hum 220Hz+chime, piano C-E-G-A 72bpm, duck -3dB at mew, no dialogue, same mew S2/S6.
TPL: [LOCK]+[SCENE]+[CAMERA]+[3200K lantern key/blue fill]+NEG
FLOW: 1 MJ --cref milo.png --cw 80 --ar 16:9 --seed 1603;2 SDXL img2img den .35 CN depth .6 seed1603;3 Kling i2v start/end-frame 5s motion 4 24fps 1080p;4 Topaz 2x den 15;5 Premiere 8f xfade, LUT70%, -14LUFS.
5s: S1 street, shakes off rain, 24mm track L>R, cold blue. S2 alley finds lit lantern, 50mm push-in CU, warm spill. S3 downpour shields lantern w/scarf, low angle, gold rim. S4 tracks puddle reflections, crane-up, gold/teal. S5 porch, hangs lantern, dolly-out, amber. S6 window, sleeps curled, glow pulses to piano, ECU fade."""

assert 900 <= len(ENTRY) <= 1000, len(ENTRY)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
