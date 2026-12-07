"""Build comparison sheets from rendered kit UI and numeric PNG references only."""
import argparse
import json
from pathlib import Path

from PIL import Image, ImageDraw

PARTS = {
    "switch": ["checked-track", "checked-thumb", "off-track", "off-thumb"],
    "dialog": ["dns-light", "dns-field", "dns-save", "dns-dark"],
    "menu": ["menu"],
    "snackbar": ["snackbar", "snackbar-fab"],
    "editor": ["editor", "editor-row", "day-chip", "editor-delete", "editor-save"],
    "picker": ["picker", "dial"],
    "swipe": ["swipe-delete"],
}


def create(reference, renders, output):
    output.mkdir(parents=True, exist_ok=True)
    for part, roles in PARTS.items():
        sheet = Image.new("RGB", (1020, 820), "#292b30")
        draw = ImageDraw.Draw(sheet)
        for i, theme in enumerate(["light", "dark"]):
            image = Image.open(renders / theme / (part + ".png")).convert("RGBA")
            image.thumbnail((306, 740))
            x = 10 + 318 * i
            draw.text((x, 8), "Kit / " + theme, fill="white")
            sheet.paste(image, (x, 36), image)
        y = 36
        draw.text((648, 8), "Phone / measured outlines and swatches", fill="white")
        for role in roles:
            spec = reference[role]
            w, h = spec["size_dp"]
            r = spec["fitted_corner_dp"]
            scale = min(.75, 330 / w, 100 / h)
            color = tuple(spec["flat_rgb"])
            draw.text((648, y), f"{role} | shot {spec['shot']:02} | {w:g} x {h:g} dp", fill="white")
            y += 16
            box = (648, y, 648 + round(w * scale), y + round(h * scale))
            if r is None:
                draw.rectangle(box, fill=color, outline="#888888")
            else:
                draw.rounded_rectangle(box, round(r * scale), fill=color, outline="#888888")
            y = box[3] + 16
        sheet.save(output / (part + ".png"))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("reference", "renders", "output"):
        parser.add_argument(name, type=Path)
    args = parser.parse_args()
    create(json.loads(args.reference.read_text()), args.renders, args.output)
