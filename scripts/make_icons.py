#!/usr/bin/env python3
"""從 icon.svg 的設計產生 PWA 需要的 PNG 圖示（192 / 512 / maskable / apple-touch）。

GitHub 上只存文字檔，PNG 由 GitHub Actions 部署時在這裡產生；
本機要預覽圖示時跑：pip install pillow && python3 scripts/make_icons.py
"""
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "icons"
BG = (20, 18, 16)        # #141210
CREAM = (242, 237, 230)  # #f2ede6
RED = (217, 45, 32)      # #d92d20


def draw(size: int, maskable: bool = False) -> Image.Image:
    """在 512 座標系畫好再縮放，maskable 版把圖形縮進安全區。"""
    scale = 2  # 超取樣抗鋸齒
    canvas = 512 * scale
    img = Image.new("RGB", (canvas, canvas), BG)
    d = ImageDraw.Draw(img)
    pad = 0.16 if maskable else 0.0  # maskable 安全區

    def x(v: float) -> float:
        return (pad + (v / 512) * (1 - 2 * pad)) * canvas

    def y(v: float) -> float:
        return (pad + (v / 512) * (1 - 2 * pad)) * canvas

    def bar(x0, y0, x1, y1, color):
        d.rounded_rectangle([x(x0), y(y0), x(x1), y(y1)], radius=10 * scale * (1 - 2 * pad), fill=color)

    bar(96, 288, 160, 416, CREAM)
    bar(192, 208, 256, 416, CREAM)
    bar(288, 144, 352, 416, RED)
    r = 34 * (1 - 2 * pad) / 512 * canvas
    d.ellipse([x(400) - r, y(112) - r, x(400) + r, y(112) + r], fill=RED)
    bar(80, 416, 432, 430, CREAM)
    return img.resize((size, size), Image.LANCZOS)


def main() -> None:
    OUT.mkdir(exist_ok=True)
    draw(192).save(OUT / "icon-192.png")
    draw(512).save(OUT / "icon-512.png")
    draw(512, maskable=True).save(OUT / "icon-maskable-512.png")
    draw(180).save(OUT / "apple-touch-icon.png")
    print("icons written to", OUT)


if __name__ == "__main__":
    main()
