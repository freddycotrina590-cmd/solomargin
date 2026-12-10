"""Generates high-resolution product cover images (1200x800) and Open Graph preview (1200x630)."""

from __future__ import annotations

import shutil
from pathlib import Path
from typing import Any

from PIL import Image, ImageDraw, ImageFont

COVER_SPECS = [
    {
        "slug": "freelance-pricing-os",
        "title": "Freelance Pricing OS",
        "subtitle": "Rate Calculator + 3-Tier Quote Builder + Proposal Pack",
        "price": "$19",
        "badge": "MOST POPULAR · EXCEL + GOOGLE SHEETS",
        "accent": (16, 185, 129),
        "bullets": [
            "3-Tab Formula-Driven Excel Workbook",
            "Break-Even & Recommended Hourly Rate Engine",
            "3-Tier Client Proposal & Rate Increase Scripts",
        ],
    },
    {
        "slug": "retainer-profit-kit",
        "title": "Retainer Profit Kit",
        "subtitle": "Tier Designer + Scope-Creep Tracker + Change Orders",
        "price": "$15",
        "badge": "RECURRING REVENUE SYSTEM",
        "accent": (56, 189, 248),
        "bullets": [
            "10h / 20h / 35h Retainer Margin Workbook",
            "Scope-Creep Effective Hourly Rate Auditor",
            "Agreement Boundary Checklist & Change Order",
        ],
    },
    {
        "slug": "solopreneur-tax-runway",
        "title": "Tax & Runway Tracker",
        "subtitle": "Quarterly Tax Reserve + 12-Month Emergency Runway",
        "price": "$12",
        "badge": "FINANCIAL SAFETY ESSENTIAL",
        "accent": (245, 158, 11),
        "bullets": [
            "Monthly Income & Deductible Expense Ledger",
            "Auto Quarterly Tax Reserve Estimator",
            "6-Month Runway & Overdue Invoice Scripts",
        ],
    },
]


def _load_font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    candidates = (
        [
            "C:/Windows/Fonts/segoeuib.ttf",
            "C:/Windows/Fonts/arialbd.ttf",
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        ]
        if bold
        else [
            "C:/Windows/Fonts/segoeui.ttf",
            "C:/Windows/Fonts/arial.ttf",
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        ]
    )
    for path in candidates:
        if Path(path).exists():
            try:
                return ImageFont.truetype(path, size=size)
            except OSError:
                continue
    return ImageFont.load_default()


def _draw_cover(spec: dict[str, Any], out_path: Path) -> None:
    w, h = 1200, 800
    img = Image.new("RGB", (w, h), (11, 17, 32))
    draw = ImageDraw.Draw(img)

    accent = spec["accent"]

    # Subtle background gradient blocks & border card
    draw.rectangle([(0, 0), (w, 12)], fill=accent)
    draw.rounded_rectangle([(56, 56), (w - 56, h - 56)], radius=28, fill=(17, 24, 39), outline=(51, 65, 85), width=3)

    # Top brand + badge
    f_brand = _load_font(28, bold=True)
    f_badge = _load_font(22, bold=True)
    f_title = _load_font(66, bold=True)
    f_sub = _load_font(28, bold=False)
    f_bullet = _load_font(26, bold=False)
    f_price = _load_font(78, bold=True)
    f_small = _load_font(22, bold=False)

    draw.ellipse([(100, 108), (120, 128)], fill=accent)
    draw.text((134, 100), "SoloMargin", font=f_brand, fill=(248, 250, 252))

    badge_w = 520
    draw.rounded_rectangle([(100, 165), (100 + badge_w, 212)], radius=24, fill=(30, 41, 59), outline=accent, width=2)
    draw.text((122, 175), spec["badge"], font=f_badge, fill=accent)

    # Title & subtitle
    draw.text((100, 248), spec["title"], font=f_title, fill=(255, 255, 255))
    draw.text((100, 336), spec["subtitle"], font=f_sub, fill=(148, 163, 184))

    # Bullets
    y = 420
    for bullet in spec["bullets"]:
        draw.ellipse([(104, y + 10), (118, y + 24)], fill=accent)
        draw.text((138, y), bullet, font=f_bullet, fill=(226, 232, 240))
        y += 58

    # Right-side price box
    draw.rounded_rectangle([(860, 405), (1095, 650)], radius=24, fill=(15, 23, 42), outline=accent, width=3)
    draw.text((905, 435), "INSTANT ZIP", font=f_badge, fill=(148, 163, 184))
    draw.text((905, 478), spec["price"], font=f_price, fill=accent)
    draw.text((900, 582), "PayPal & Card", font=f_small, fill=(226, 232, 240))

    # Footer bar
    draw.text((100, 668), "Excel (.xlsx) + Markdown Templates · Instant Download · Lifetime Access", font=f_small, fill=(148, 163, 184))

    out_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(out_path, format="PNG")


def _draw_og_cover(out_path: Path) -> None:
    w, h = 1200, 630
    img = Image.new("RGB", (w, h), (11, 17, 32))
    draw = ImageDraw.Draw(img)
    accent = (16, 185, 129)

    draw.rectangle([(0, 0), (w, 10)], fill=accent)
    draw.rounded_rectangle([(48, 48), (w - 48, h - 48)], radius=24, fill=(17, 24, 39), outline=(51, 65, 85), width=3)

    f_brand = _load_font(32, bold=True)
    f_title = _load_font(58, bold=True)
    f_sub = _load_font(28, bold=False)
    f_pill = _load_font(22, bold=True)

    draw.ellipse([(96, 98), (118, 120)], fill=accent)
    draw.text((132, 92), "SoloMargin", font=f_brand, fill=(255, 255, 255))

    draw.text((96, 175), "Free Freelance Calculators", font=f_title, fill=(255, 255, 255))
    draw.text((96, 248), "& Pro Excel Pricing Kits", font=f_title, fill=accent)
    draw.text((96, 345), "8 Free Financial Calculators · Instant Excel Templates ($12–$19)", font=f_sub, fill=(148, 163, 184))

    draw.rounded_rectangle([(96, 440), (490, 502)], radius=16, fill=accent)
    draw.text((126, 458), "Price With Real Margin ->", font=f_pill, fill=(5, 46, 22))

    out_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(out_path, format="PNG")


def generate_all_covers(products_covers_dir: Path, dist_assets_dir: Path) -> list[Path]:
    """Generate 3 product covers (1200x800) + og-cover.png (1200x630) and mirror to dist/assets/covers."""
    dist_covers_dir = dist_assets_dir / "covers"
    products_covers_dir.mkdir(parents=True, exist_ok=True)
    dist_covers_dir.mkdir(parents=True, exist_ok=True)

    written: list[Path] = []
    for spec in COVER_SPECS:
        filename = f"{spec['slug']}-cover.png"
        prod_cover = products_covers_dir / filename
        dist_cover = dist_covers_dir / filename
        _draw_cover(spec, prod_cover)
        shutil.copy2(prod_cover, dist_cover)
        written.extend([prod_cover, dist_cover])

    og_path = dist_assets_dir / "og-cover.png"
    _draw_og_cover(og_path)
    written.append(og_path)
    return written
