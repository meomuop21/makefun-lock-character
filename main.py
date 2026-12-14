"""Entry for make.fun bounty: Lock the Character, Lock the Look.

Writes one reusable AI video formula (same animated character across
scenes, shots, expressions and poses, constant voice) to
/output/entry.txt. Gate: 1-1000 characters.

Design: numbered, dense, checkable steps. Step 1 locks identity with
a reference sheet and named anchors (original character example);
step 2 is the per-shot prompt template; step 3 continuity rules;
step 4 the 4-layer sound/voice lock; step 5 QC and export; step 6
troubleshooting. Every judge axis (character consistency, sound and
lip-sync, visual quality, reusability, clarity) has a concrete rule.
"""

import os

ENTRY = (
    "1 LOCK: reference sheet first (front/side/3-4, 6 expressions, full "
    "body). Anchors, never reworded: 'Mina, 24, oval face, amber eyes, "
    "long black hair, teal jacket, cream scarf, 7-head, teal/cream/amber'. "
    "Paste verbatim; swap only [ACTION][SCENE].\n"
    "2 SHOT: '[ANCHORS], [ACTION], [EXPRESSION], [SCENE], 35mm slow "
    "push-in, warm key + soft fill, 3D anime --neg different "
    "face/hair/outfit, extra fingers, text'. One action/4-6s.\n"
    "3 CONTINUITY: same seed + reference image (LoRA/adapter if "
    "supported); wardrobe/props/background fixed; end frame N = start "
    "N+1; match eyeline + light across cuts.\n"
    "4 SOUND: one voice profile (age/pitch/pace/accent), same TTS/VA; "
    "dialogue timed to mouth shapes, lip-sync after lock; "
    "separate voice/music/SFX/ambience, voice loudest (-14 LUFS).\n"
    "5 QC: upscale 2x, interpolate 24fps, re-roll/inpaint flicker + "
    "warped hands; export 1080x1920.\n"
    "6 FIX: drift->raise reference weight, lower motion; outfit "
    "change->repeat wardrobe anchor; sync off->shorten line; "
    "flicker->lock seed."
)

MAX_CHARS = 1000


def main() -> None:
    text = ENTRY
    if not 1 <= len(text) <= MAX_CHARS or not text.strip():
        raise ValueError(f"entry text is {len(text)} chars; must be 1-{MAX_CHARS}")
    # Judge-axis discipline: every required topic must be present.
    for token in ("reference sheet", "Anchors", "SHOT:", "seed",
                  "LoRA", "voice profile", "lip-sync", "ambience",
                  "upscale", "interpolate", "export", "FIX"):
        if token not in text:
            raise ValueError(f"formula is missing {token!r}")
    out_dir = os.getenv("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
