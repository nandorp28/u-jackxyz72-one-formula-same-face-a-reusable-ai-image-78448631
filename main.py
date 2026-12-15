"""Write the same-face image formula to /output/entry.txt (gate: 1-1000 chars)."""

import os

LINES = [
    "NIA_V1 paste FACE+LOOK verbatim;edit {slots};never mirror.",
    "FACE Nia Okoro,47:W:H1:1.28,square jaw;brown skin,pores,laugh lines;dark eyes gap=.9W,L 1mm lower;arched brows;broad nose alar=.34W,gold stud R nostril;full lips mouth=.42W,tooth gap;4mm mole R cheek;silver crop,pale crescent L hairline.",
    "LOOK ink screenprint,halftone45,grain;ONLY #1D2A6B/#E4572E/#F2D8A7/#141414;hard key upper-R60,6500K,shadow lower-L,coral rim L,3:1,catchlight2.",
    "REF front/3-4/profile sheet;face-ref.80,style.35,seed4701.",
    "USE [FACE]+[LOOK]+{SCENE=ferry}{POSE=3/4,gaze lens}{EXPR=half-smile}{WEAR=indigo jacket}{PROP=none}{CAM=50mm waist-up};NEG younger,smooth,mirror,extra fingers,colours.Recast:swap FACE+seed.",
    "SCENES 1 ferry dawn,gripping rail;2 pottery,coral apron,bowl;3 night train,sand scarf,window reflection-same mole/stud/crescent/shadow.",
    "QC PASS/FAIL overlay50%:eye-gap/mole/stud exact;shadow lower-L;eyedropper=4hex;halftone on;5 fingers;age47 lines.FAIL:inpaint face/palette,never flip;regen if geometry moves.",
]

REQUIRED = ["FACE", "LOOK", "SCENE", "POSE", "WEAR", "CAM", "SCENES", "QC PASS/FAIL"]


def build_entry() -> str:
    entry = "\n".join(LINES)
    missing = [token for token in REQUIRED if token not in entry]
    if missing:
        raise ValueError(f"missing required sections: {missing}")
    if not 1 <= len(entry) <= 1000:
        raise ValueError(f"entry must be 1-1000 chars, got {len(entry)}")
    return entry


def main() -> None:
    entry = build_entry()
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(entry)
    print(f"wrote {len(entry)} chars")


if __name__ == "__main__":
    main()
