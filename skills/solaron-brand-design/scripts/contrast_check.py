#!/usr/bin/env python3
"""Tỷ lệ tương phản WCAG cho màu SolarOn.

  contrast_check.py              # bảng mọi cặp chữ/nền thương hiệu
  contrast_check.py 00CB6E FFFFFF
"""
import sys

BRAND = {
    'Navy': '071B49', 'Green': '00CB6E', 'White': 'FFFFFF', 'Cloud': 'F7F8FA', 'Steel': '3A4660',
    'Midnight': '030D26', 'Leaf': '007543', 'Mint': 'DDF7EA', 'Sky': 'CFE8FF', 'Sand': 'F7F1E6',
    'SunGold': 'FFC447', 'Mist': 'C9D2E3',
}


def lum(h):
    h = h.lstrip('#')
    def ch(v):
        v = int(v, 16) / 255
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = (ch(h[i:i + 2]) for i in (0, 2, 4))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def ratio(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def verdict(r):
    return 'OK mọi cỡ' if r >= 4.5 else ('chỉ chữ lớn' if r >= 3 else 'KHÔNG dùng cho chữ')


if __name__ == '__main__':
    a = [x for x in sys.argv[1:]]
    if len(a) == 2:
        fg, bg = (BRAND.get(x, x) for x in a)
        r = ratio(fg, bg)
        print(f'{a[0]} trên {a[1]}: {r:.2f}:1 → {verdict(r)}')
    else:
        texts = ['Navy', 'White', 'Green', 'Leaf', 'Steel', 'SunGold', 'Mist']
        bgs = ['White', 'Cloud', 'Sand', 'Mint', 'Sky', 'Navy', 'Midnight', 'SunGold', 'Green']
        print('chữ \\ nền'.ljust(10) + ''.join(b.rjust(9) for b in bgs))
        for t in texts:
            print(t.ljust(10) + ''.join((f'{ratio(BRAND[t], BRAND[b]):.1f}' if t != b else '–').rjust(9) for b in bgs))
        print('\nChuẩn: ≥4,5 chữ nội dung · ≥3 chữ lớn. Cặp bị cấm dù đạt số: Sun Gold trên nền sáng.')
