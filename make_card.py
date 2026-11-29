"""Render a clean, high-resolution business card PNG and the QR code.

Usage:  python make_card.py
Outputs: docs/LiHongqun_BusinessCard.png, docs/logo.png, QR_Code.png
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import qrcode

ROOT = Path(__file__).parent
DOCS = ROOT / "docs"
DOCS.mkdir(exist_ok=True)
FONTS = Path("C:/Windows/Fonts")
SITE_URL = "https://yeye-coder.github.io/business-card/"

NAVY = (29, 52, 97)
TEXT = (45, 45, 50)
GREY = (110, 115, 125)
TEAL = (38, 166, 170)

W, H = 2100, 1200  # 3.5 x 2 in at 600 dpi


def font(name, size, index=0):
    return ImageFont.truetype(str(FONTS / name), size, index=index)


def make_card():
    card = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(card)

    # Logo
    logo = Image.open(ROOT / "SP_Group_Logo.png").convert("RGBA")
    lw = 760
    logo = logo.resize((lw, round(logo.height * lw / logo.width)), Image.LANCZOS)
    card.paste(logo, (110, 110), logo)
    logo.save(DOCS / "logo.png")

    # Tagline: left-aligned with the "SP" wordmark, just under the logo,
    # ~1.3x the wordmark's width (as on the printed card).
    scale = lw / 847                      # source logo is 847 px wide
    text_x = 110 + round(330 * scale)     # "SP" starts ~330 px into the source logo
    target_w = 1.3 * (820 - 330) * scale  # wordmark spans ~330..820 px in the source
    tagline = "Empowering the Future of Energy"
    size = 40
    while d.textlength(tagline, font=font("seguisb.ttf", size + 1)) <= target_w:
        size += 1
    d.text((text_x, 110 + logo.height - 10), tagline, font=font("seguisb.ttf", size), fill=NAVY)

    # Accent bar
    d.rectangle([0, H - 22, W, H], fill=TEAL)

    # Name block
    x, y = 120, 560
    name_f = font("segoeuib.ttf", 78)
    d.text((x, y), "Dr LI Hongqun", font=name_f, fill=NAVY)
    nx = x + d.textlength("Dr LI Hongqun  ", font=name_f)
    d.text((nx, y + 6), "李宏群 博士", font=font("msyhbd.ttc", 70), fill=NAVY)
    d.text((x, y + 115), "Senior Principal Engineer", font=font("segoeui.ttf", 56), fill=TEXT)
    d.text((x, y + 190), "SP Group-NTU Joint Lab", font=font("segoeui.ttf", 56), fill=TEXT)

    # Contacts
    cf = font("segoeui.ttf", 52)
    d.text((x, 900), "lihq@spgroup.com.sg", font=cf, fill=TEXT)
    d.text((x, 980), "spgroup.com.sg", font=cf, fill=GREY)
    rx = 1230
    d.text((rx, 900), "Direct:", font=cf, fill=GREY)
    d.text((rx, 980), "Mobile:", font=cf, fill=GREY)
    d.text((rx + 230, 900), "+65 6916 8409", font=cf, fill=TEXT)
    d.text((rx + 230, 980), "+65 9128 3720", font=cf, fill=TEXT)

    card.save(DOCS / "LiHongqun_BusinessCard.png", dpi=(600, 600), optimize=True)


def make_qr():
    qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_H, box_size=20, border=4)
    qr.add_data(SITE_URL)
    qr.make(fit=True)
    img = qr.make_image(fill_color=NAVY, back_color="white").convert("RGB")
    img.save(ROOT / "QR_Code.png")
    img.save(DOCS / "qr.png")


if __name__ == "__main__":
    make_card()
    make_qr()
    print("done")
