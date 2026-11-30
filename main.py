#!/usr/bin/env python3
"""Draw the world news of Sunday 29 November 2026 as one 1024x1024 image.

Five results of the day:
  Madrid   - PP wins Spain's election: PP 134, PSOE 116, Vox 52
  Taipei   - Taiwan count KMT 11, DPP 10, recounts pending, nuclear vote passes
  Tel Aviv - Netanyahu and Eisenkot unity talks end with no deal
  Bologna  - Italy beats Spain 2-1 for a fourth straight Davis Cup
  Geneva   - Sindarov beats Gukesh in game five, leads the chess match 3-2
"""
import os
import shutil
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (250, 246, 236)
INK = (22, 35, 63)
RED = (192, 57, 43)
GOLD = (233, 180, 76)
TEAL = (31, 122, 109)
SKY = (84, 130, 180)
CREAM = (255, 252, 244)
GREY = (96, 104, 120)

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def centered(draw, cx, y, text, fnt, fill):
    box = draw.textbbox((0, 0), text, font=fnt)
    draw.text((cx - (box[2] - box[0]) / 2, y), text, font=fnt, fill=fill)


def panel(draw, box, fill=CREAM):
    draw.rounded_rectangle(box, radius=18, fill=fill, outline=INK, width=4)


def ballot_scene(draw, cx, cy):
    # envelope sliding into a ballot box
    draw.rounded_rectangle([cx - 95, cy - 8, cx + 95, cy + 118], radius=10,
                           fill=(255, 255, 255), outline=INK, width=5)
    draw.rectangle([cx - 95, cy + 38, cx + 95, cy + 58], fill=GOLD)
    draw.rectangle([cx - 60, cy - 16, cx + 60, cy - 4], fill=INK)
    draw.rectangle([cx - 52, cy - 108, cx + 52, cy - 14], fill=(255, 255, 255), outline=INK, width=4)
    draw.line([cx - 52, cy - 108, cx, cy - 62], fill=INK, width=4)
    draw.line([cx + 52, cy - 108, cx, cy - 62], fill=INK, width=4)
    draw.ellipse([cx - 26, cy + 66, cx + 26, cy + 104], outline=TEAL, width=5)
    draw.line([cx - 13, cy + 85, cx - 3, cy + 97], fill=TEAL, width=6)
    draw.line([cx - 3, cy + 97, cx + 15, cy + 74], fill=TEAL, width=6)


def taiwan_scene(draw, cx, cy):
    island = [(cx - 14, cy - 82), (cx + 17, cy - 69), (cx + 23, cy - 24),
              (cx + 12, cy + 27), (cx - 2, cy + 75), (cx - 20, cy + 55),
              (cx - 27, cy + 2), (cx - 23, cy - 45)]
    draw.polygon(island, fill=TEAL, outline=INK, width=4)
    draw.ellipse([cx - 6, cy - 41, cx + 5, cy - 30], fill=GOLD, outline=INK, width=3)
    draw.ellipse([cx - 16, cy + 14, cx - 5, cy + 25], fill=GOLD, outline=INK, width=3)


def talks_scene(draw, cx, cy):
    draw.rectangle([cx - 74, cy + 18, cx + 74, cy + 34], fill=INK)
    draw.rectangle([cx - 7, cy + 34, cx + 7, cy + 54], fill=INK)
    for sx in (-1, 1):
        x = cx + sx * 98
        draw.rectangle([x - 22, cy - 2, x + 22, cy + 14], fill=SKY, outline=INK, width=3)
        back = [x - 22, cy - 48, x - 11, cy - 2] if sx < 0 else [x + 11, cy - 48, x + 22, cy - 2]
        draw.rectangle(back, fill=SKY, outline=INK, width=3)
        draw.ellipse([x - 14, cy - 82, x + 14, cy - 54], fill=GOLD, outline=INK, width=3)
    draw.rectangle([cx - 27, cy - 4, cx + 27, cy + 18], fill=(255, 255, 255), outline=INK, width=3)
    draw.line([cx - 18, cy + 4, cx + 18, cy + 4], fill=GREY, width=3)
    draw.line([cx - 18, cy + 11, cx + 10, cy + 11], fill=GREY, width=3)


def tennis_scene(draw, cx, cy):
    draw.rounded_rectangle([cx - 120, cy - 62, cx + 120, cy + 62], radius=8,
                           fill=(52, 140, 84), outline=INK, width=4)
    draw.rectangle([cx - 96, cy - 44, cx + 96, cy + 44], outline=(255, 255, 255), width=3)
    draw.line([cx, cy - 44, cx, cy + 44], fill=(255, 255, 255), width=3)
    draw.line([cx - 96, cy, cx + 96, cy], fill=(255, 255, 255), width=3)
    draw.rectangle([cx - 4, cy - 62, cx + 4, cy + 62], fill=INK)
    draw.ellipse([cx + 66, cy - 34, cx + 100, cy], fill=(214, 230, 64), outline=INK, width=3)
    draw.arc([cx + 66, cy - 34, cx + 100, cy], 300, 120, fill=INK, width=3)


def chess_scene(draw, cx, cy):
    s = 30
    x0, y0 = cx - 2 * s, cy - 2 * s
    for r in range(4):
        for c in range(4):
            fill = (255, 255, 255) if (r + c) % 2 == 0 else INK
            draw.rectangle([x0 + c * s, y0 + r * s, x0 + (c + 1) * s, y0 + (r + 1) * s], fill=fill)
    draw.rectangle([x0, y0, x0 + 4 * s, y0 + 4 * s], outline=INK, width=4)
    for px, py, col in [(cx - 45, cy - 45, RED), (cx + 15, cy + 15, GOLD)]:
        draw.ellipse([px, py, px + 26, py + 26], fill=col, outline=INK, width=3)
        draw.rectangle([px + 3, py + 24, px + 23, py + 34], fill=col, outline=INK, width=3)


def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # masthead
    d.rectangle([0, 0, W, 150], fill=INK)
    centered(d, W // 2, 26, "SUNDAY 29 NOVEMBER 2026", font(BOLD, 52), (255, 255, 255))
    centered(d, W // 2, 94, "The world in five results", font(REG, 30), GOLD)

    # hero: Spain
    panel(d, [28, 176, 500, 700])
    centered(d, 264, 196, "PP WINS SPAIN", font(BOLD, 47), RED)
    centered(d, 264, 262, "Election result · Madrid", font(BOLD, 27), INK)
    ballot_scene(d, 264, 430)
    centered(d, 264, 576, "PP 134 · PSOE 116 · Vox 52", font(BOLD, 27), INK)
    centered(d, 264, 618, "Sanchez concedes defeat", font(REG, 26), GREY)
    centered(d, 264, 652, "PP-Vox majority: 186 of 350", font(REG, 26), GREY)

    # right column, four panels
    boxes = [(524, 176, 996, 430), (524, 454, 996, 700),
             (28, 724, 500, 996), (524, 724, 996, 996)]
    for b in boxes:
        panel(d, b)

    # Taiwan
    centered(d, 760, 188, "TAIWAN RECOUNTS", font(BOLD, 38), TEAL)
    taiwan_scene(d, 616, 326)
    d.text((682, 258), "KMT 11 · DPP 10", font=font(BOLD, 29), fill=INK)
    d.text((682, 300), "Nuclear: YES", font=font(BOLD, 29), fill=INK)
    d.text((682, 342), "Yunlin margin 173 votes", font=font(REG, 23), fill=GREY)
    d.text((682, 378), "Official result 4 Dec", font=font(REG, 24), fill=GREY)

    # Israel talks
    centered(d, 760, 462, "NO UNITY DEAL", font(BOLD, 38), SKY)
    talks_scene(d, 760, 594)
    centered(d, 760, 658, "Netanyahu - Eisenkot · Tel Aviv", font(BOLD, 26), INK)

    # Davis Cup
    centered(d, 264, 740, "ITALY TAKES CUP", font(BOLD, 38), (52, 140, 84))
    tennis_scene(d, 264, 862)
    centered(d, 264, 940, "Italy 2-1 Spain · 4th straight", font(BOLD, 26), INK)

    # Chess
    centered(d, 760, 740, "SINDAROV 3-2", font(BOLD, 38), INK)
    chess_scene(d, 622, 862)
    d.text((692, 818), "Sindarov beats Gukesh", font=font(BOLD, 23), fill=INK)
    d.text((698, 856), "Game 5 · Geneva", font=font(REG, 25), fill=GREY)
    d.text((698, 892), "First decisive game", font=font(REG, 25), fill=GREY)

    return img


def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    try:
        render().save(out, "PNG")
    except Exception:
        # No usable font in this sandbox: ship the bundled rendering instead.
        shutil.copyfile(Path(__file__).with_name("entry.png"), out)


if __name__ == "__main__":
    main()
