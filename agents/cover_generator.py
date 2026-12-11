"""Genera portadas PNG en alta resolución (1200x800) y Open Graph (1200x630) para MargenChef."""

from __future__ import annotations

import shutil
from pathlib import Path
from typing import Any

from PIL import Image, ImageDraw, ImageFont

COVER_SPECS = [
    {
        "slug": "sistema-costeo-recetas-pro",
        "title": "Costeo de Recetas PRO",
        "subtitle": "Escandallo Automático + Rappi / PedidosYa / UberEats + Menú",
        "price": "$15",
        "badge": "MÁS VENDIDO · EXCEL + GOOGLE SHEETS",
        "accent": (16, 185, 129),
        "bullets": [
            "5 Hojas Conectadas + 2 Gráficos de Rentabilidad",
            "Base de Insumos con Merma y Semáforo Food Cost",
            "Precios Exactos para Delivery sin Perder Utilidad",
        ],
    },
    {
        "slug": "kit-rentabilidad-reposteria",
        "title": "Rentabilidad Repostería",
        "subtitle": "Cotizador de Tortas, Cupcakes, Horno, Mano de Obra y Pedidos",
        "price": "$12",
        "badge": "IDEAL PASTELERÍA Y EMPRENDIMIENTOS",
        "accent": (56, 189, 248),
        "bullets": [
            "Costo Real por Gramo (Insumos + Cajas + Gas)",
            "Cotizador con Margen y Precio Mayorista Automático",
            "Agenda de Pedidos con Anticipos 50% y Saldos",
        ],
    },
    {
        "slug": "control-financiero-restaurante",
        "title": "Control Gastro PRO",
        "subtitle": "Prime Cost + Punto de Equilibrio + Flujo de Caja 12 Meses",
        "price": "$17",
        "badge": "CONTROL TOTAL · RESTAURANTES Y CAFÉS",
        "accent": (245, 158, 11),
        "bullets": [
            "Dashboard Anual con Alerta Prime Cost <= 60%",
            "Punto de Equilibrio Mensual y Tickets por Día",
            "Flujo de Caja Salón vs Delivery + Compras SUMIF",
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
    draw.rectangle([(0, 0), (w, 12)], fill=accent)
    draw.rounded_rectangle([(56, 56), (w - 56, h - 56)], radius=28, fill=(17, 24, 39), outline=(51, 65, 85), width=3)

    f_brand = _load_font(28, bold=True)
    f_badge = _load_font(21, bold=True)
    f_title = _load_font(62, bold=True)
    f_sub = _load_font(25, bold=False)
    f_bullet = _load_font(25, bold=False)
    f_price = _load_font(78, bold=True)
    f_small = _load_font(21, bold=False)

    draw.ellipse([(100, 108), (120, 128)], fill=accent)
    draw.text((134, 100), "MargenChef", font=f_brand, fill=(248, 250, 252))

    badge_w = 570
    draw.rounded_rectangle([(100, 165), (100 + badge_w, 212)], radius=24, fill=(30, 41, 59), outline=accent, width=2)
    draw.text((122, 175), spec["badge"], font=f_badge, fill=accent)

    draw.text((100, 248), spec["title"], font=f_title, fill=(255, 255, 255))
    draw.text((100, 336), spec["subtitle"], font=f_sub, fill=(148, 163, 184))

    y = 420
    for bullet in spec["bullets"]:
        draw.ellipse([(104, y + 10), (118, y + 24)], fill=accent)
        draw.text((138, y), bullet, font=f_bullet, fill=(226, 232, 240))
        y += 58

    draw.rounded_rectangle([(860, 405), (1095, 650)], radius=24, fill=(15, 23, 42), outline=accent, width=3)
    draw.text((888, 435), "DESCARGA ZIP", font=f_badge, fill=(148, 163, 184))
    draw.text((905, 478), spec["price"], font=f_price, fill=accent)
    draw.text((896, 582), "PayPal / Tarjeta", font=f_small, fill=(226, 232, 240))

    draw.text((100, 668), "Excel (.xlsx) con Gráficos y Fórmulas + Plantillas · Acceso de por Vida", font=f_small, fill=(148, 163, 184))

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
    f_title = _load_font(54, bold=True)
    f_sub = _load_font(26, bold=False)
    f_pill = _load_font(22, bold=True)

    draw.ellipse([(96, 98), (118, 120)], fill=accent)
    draw.text((132, 92), "MargenChef", font=f_brand, fill=(255, 255, 255))

    draw.text((96, 175), "Calculadoras Gratis de Costeo", font=f_title, fill=(255, 255, 255))
    draw.text((96, 245), "Delivery, Repostería y Menú", font=f_title, fill=accent)
    draw.text((96, 345), "8 Herramientas Gratis · Sistemas Excel Pro con Gráficos ($12–$17)", font=f_sub, fill=(148, 163, 184))

    draw.rounded_rectangle([(96, 440), (540, 502)], radius=16, fill=accent)
    draw.text((126, 458), "Calcula tu Margen Real ->", font=f_pill, fill=(5, 46, 22))

    out_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(out_path, format="PNG")


def generate_all_covers(products_covers_dir: Path, dist_assets_dir: Path) -> list[Path]:
    """Genera las 3 portadas de MargenChef + og-cover.png limpiando portadas obsoletas."""
    dist_covers_dir = dist_assets_dir / "covers"
    products_covers_dir.mkdir(parents=True, exist_ok=True)
    dist_covers_dir.mkdir(parents=True, exist_ok=True)

    for folder in (products_covers_dir, dist_covers_dir):
        for old_png in folder.glob("*.png"):
            old_png.unlink()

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
