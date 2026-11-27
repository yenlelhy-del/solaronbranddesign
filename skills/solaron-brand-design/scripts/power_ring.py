#!/usr/bin/env python3
"""Xuất <g> SVG “vòng nút nguồn” – đúng glyph chữ o trong logo – đặt tâm (CX, CY), bán kính ngoài R.

  power_ring.py 960 840 190 '#FFFFFF' [opacity]  > ring.svgfrag
Màu đúng luật: trắng trên Mint · Mint #DDF7EA trên trắng · #12306E trên Navy. Tối đa 1 vòng/bài, cắt mép khung.
"""
import re
import sys
from pathlib import Path

SRC = Path(__file__).resolve().parents[1] / 'assets/supergraphic/power_ring_White.svg'
CX, CY, R = 1642.1, 1804.6, 970.0   # tâm và bán kính ngoài của glyph trong hệ toạ độ viewBox 3284


def ring(cx, cy, r, color='#FFFFFF', opacity=1.0):
    svg = SRC.read_text()
    body = re.search(r'<svg[^>]*>(.*)</svg>', svg, re.S).group(1)
    body = re.sub(r'fill="#[0-9A-Fa-f]{6}"', f'fill="{color}"', body)
    s = r / R
    return f'<g opacity="{opacity}" transform="translate({cx - CX * s:.1f},{cy - CY * s:.1f}) scale({s:.5f})">{body}</g>'


if __name__ == '__main__':
    a = sys.argv[1:]
    if len(a) < 3:
        sys.exit(__doc__)
    print(ring(float(a[0]), float(a[1]), float(a[2]), a[3] if len(a) > 3 else '#FFFFFF', float(a[4]) if len(a) > 4 else 1.0))
