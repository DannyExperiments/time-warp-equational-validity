"""Render the shared worked example as a GIF and a standalone HTML guide."""

import json
import os
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent

STAGES = [
    {
        "heading": "Separate the outputs",
        "left": ["L  (f ∘ g)′(5) < 3"],
        "right": ["H  id(5) ≥ 3"],
        "note": "A counterexample starts by separating both outputs at the same threshold.",
    },
    {
        "heading": "Cross the involution",
        "left": ["L  (f ∘ g)′(5) < 3", "H  (f ∘ g)(3) ≥ 5"],
        "right": ["H  id(5) ≥ 3"],
        "note": "A positive finite threshold becomes the new input. The comparison changes sign.",
    },
    {
        "heading": "Split the composition",
        "left": ["H  (f ∘ g)(3) ≥ 5", "H  g(3) ≥ 4", "H  f(4) ≥ 5"],
        "right": ["H  id(5) ≥ 3", "Observed values", "g(3) = 4,    f(4) = 5"],
        "note": "The guessed intermediate value is 4. Either map can use n ↦ n+1 for n>0.",
    },
    {
        "heading": "Compress the finite labels",
        "left": ["H  (f ∘ g)(1) ≥ 3", "H  g(1) ≥ 2", "H  f(2) ≥ 3"],
        "right": ["H  id(3) ≥ 1", "Finite labels by rank", "0 → 0,  3 → 1,  4 → 2,  5 → 3"],
        "note": "The compressed low-left comparison is (f ∘ g)′(3) < 1. Every comparison is preserved.",
    },
    {
        "heading": "Distinguish the two tails",
        "left": ["extended id(λ) = λ", "extended id(ω) = ω"],
        "right": ["extended j(λ) = ω", "extended j(ω) = ω", "j(0) = 0,   j(n) = ω for n > 0"],
        "note": "Both maps take ω at ω. Only j takes ω at a finite input. The λ-label detects the difference.",
    },
]


def font(size, bold=False):
    if bold:
        default = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
        path = os.environ.get("TW_GUIDE_BOLD", default)
    else:
        default = "/System/Library/Fonts/Supplemental/Arial Unicode.ttf"
        path = os.environ.get("TW_GUIDE_REGULAR", default)
    return ImageFont.truetype(path, size)


def draw(stage, index):
    image = Image.new("RGB", (1080, 584), "#101928")
    canvas = ImageDraw.Draw(image)
    canvas.text((55, 40), "TIME-WARP EQUATIONAL VALIDITY", fill="#81ddca", font=font(19, True))
    canvas.text((55, 88), stage["heading"], fill="#f7f9ff", font=font(49, True))
    for x, column in ((55, "left"), (555, "right")):
        canvas.rounded_rectangle((x, 178, x + 470, 405), radius=22, fill="#1e2b41")
        for row, line in enumerate(stage[column]):
            canvas.text((x + 25, 211 + 57 * row), line, fill="#f7f9ff", font=font(29))
    note = stage["note"]
    words = note.split()
    lines = [""]
    for word in words:
        candidate = (lines[-1] + " " + word).strip()
        if canvas.textlength(candidate, font=font(25)) > 968:
            lines.append(word)
        else:
            lines[-1] = candidate
    canvas.multiline_text((55, 443), "\n".join(lines), fill="#b8c9dc", font=font(25), spacing=6)
    for step in range(len(STAGES)):
        x = 56 + 37 * step
        canvas.rounded_rectangle((x, 548, x + 24, 556), radius=4,
                                 fill="#81ddca" if step == index else "#3f536d")
    return image


def main():
    frames = [draw(stage, index) for index, stage in enumerate(STAGES)]
    frames[0].save(HERE / "guide.gif", save_all=True, append_images=frames[1:],
                   duration=[2300, 2600, 2800, 3300, 3600], loop=0, optimize=False)
    template = (HERE / "viewer-template.html").read_text()
    output = template.replace("__STAGES_JSON__", json.dumps(STAGES, ensure_ascii=False))
    (HERE / "explore.html").write_text(output)


if __name__ == "__main__":
    main()
