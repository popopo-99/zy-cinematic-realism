"""Local visual checks for stills or extracted frames. Optional dependency: Pillow."""
import argparse
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageOps


def proof(paths, width=320):
    """Preserve aspect ratio, whole frame and input order. No exposure normalization."""
    if not 1 <= len(paths) <= 12 or not 160 <= width <= 640:
        raise ValueError("Use 1–12 frames and a column width of 160–640 pixels")
    height = width * 9 // 16
    sheet = Image.new("RGB", (width * 3, 28 + height * len(paths)), "#242424")
    draw = ImageDraw.Draw(sheet)
    for i, title in enumerate(("Thumbnail", "Grayscale", "Value masses")):
        draw.text((width * i + 8, 6), title, fill="white")
    for row, path in enumerate(paths):
        with Image.open(path) as source:
            frame = ImageOps.exif_transpose(source).convert("RGBA")
            frame.thumbnail((width, height), Image.Resampling.LANCZOS)
            matte = Image.new("RGB", frame.size, "#808080")
            matte.paste(frame, mask=frame.getchannel("A"))
        gray = ImageOps.grayscale(matte)
        masses = gray.filter(ImageFilter.GaussianBlur(min(gray.size) / 40))
        for col, panel in enumerate((matte, gray, masses)):
            x = col * width + (width - panel.width) // 2
            y = 28 + row * height + (height - panel.height) // 2
            sheet.paste(panel, (x, y))
    return sheet


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("frames", nargs="+", type=Path)
    parser.add_argument("-o", "--output", type=Path, required=True)
    args = parser.parse_args()
    if args.output.suffix.lower() != ".png":
        parser.error("Output must be a new PNG")
    sheet = proof(args.frames)
    with args.output.open("xb") as out:
        sheet.save(out, "PNG")
