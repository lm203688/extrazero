#!/usr/bin/env python3
"""Draw the 1024x1024 App Store icon for Compile Errors: The Extra Zero."""
import os
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT = os.path.join(ROOT, "assets", "fonts", "Lato-Black.ttf")


def main():
    S = 2048
    img = Image.new("RGB", (S, S), (13, 26, 22))
    d = ImageDraw.Draw(img)
    # Cloth grid and warm lamp glow.
    for i in range(0, S, 128):
        d.line([(i, 0), (i, S)], fill=(20, 37, 31), width=3)
        d.line([(0, i), (S, i)], fill=(20, 37, 31), width=3)
    glow = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([1180, -420, 2400, 850], fill=(230, 184, 92, 80))
    glow = glow.filter(ImageFilter.GaussianBlur(260))
    img = Image.alpha_composite(img.convert("RGBA"), glow).convert("RGB")
    d = ImageDraw.Draw(img)
    # Brass frame.
    d.rounded_rectangle([112, 112, S - 112, S - 112], radius=220, outline=(110, 80, 39), width=54)
    d.rounded_rectangle([112, 112, S - 112, S - 112], radius=220, outline=(230, 184, 92), width=26)
    d.rounded_rectangle([186, 186, S - 186, S - 186], radius=158, outline=(185, 137, 69), width=10)
    # Ledger book shadow and cover.
    d.rounded_rectangle([370, 490, S - 300, S - 380], radius=96, fill=(0, 0, 0, 105))
    d.rounded_rectangle([330, 440, S - 340, S - 430], radius=90, fill=(110, 80, 39))
    d.rounded_rectangle([330, 440, S - 340, S - 430], radius=90, outline=(230, 184, 92), width=22)
    # Paper page.
    d.rounded_rectangle([430, 540, S - 440, S - 530], radius=38, fill=(242, 230, 200))
    d.rounded_rectangle([430, 540, S - 440, S - 530], radius=38, outline=(185, 169, 131), width=12)
    # Ruled lines.
    for y in [760, 900, 1040, 1180, 1320]:
        d.line([(560, y), (S - 600, y)], fill=(185, 169, 131), width=8)
    # Red margin rule.
    d.line([(690, 610), (690, S - 600)], fill=(142, 47, 37), width=10)
    # Giant red zero.
    f0 = ImageFont.truetype(FONT, 800)
    text = "0"
    box = d.textbbox((0, 0), text, font=f0)
    tw, th = box[2] - box[0], box[3] - box[1]
    tx = (S - tw) / 2 - box[0] + 110
    ty = (S - th) / 2 - box[1] - 25
    d.text((tx, ty), text, font=f0, fill=(142, 47, 37))
    # Brass ring around the zero.
    d.ellipse([S / 2 - 270, S / 2 - 410, S / 2 + 560, S / 2 + 420], outline=(230, 184, 92), width=22)
    # Ribbon bookmark.
    d.rectangle([S - 620, 600, S - 560, S - 390], fill=(142, 47, 37))
    d.polygon([(S - 620, S - 390), (S - 590, S - 320), (S - 560, S - 390)], fill=(110, 80, 39))
    img = img.resize((1024, 1024), Image.LANCZOS)
    icon = os.path.join(ROOT, "assets", "icon.png")
    web = os.path.join(ROOT, "web", "icon.png")
    os.makedirs(os.path.dirname(web), exist_ok=True)
    img.save(icon)
    img.save(web)
    print("ICON PASS", icon, img.size, img.mode)


if __name__ == "__main__":
    main()