#!/usr/bin/env python3
"""Quét file HTML/CSS/SVG/MD/TXT tìm lỗi nhận diện SolarOn. Thoát mã 1 nếu có lỗi.

  brand_lint.py index.html styles.css post.svg
"""
import re
import sys
from pathlib import Path

RULES = [
    # (mức, mã, regex, thông báo)
    ('LỖI', 'ten-thuong-hieu', r'(?<![\w/.\-])(SOLARON|Solaron|Solar On)(?![\w.\-])',
     'Trong văn bản viết “SolarOn” (logo mới là hình chữ thường).'),
    ('LỖI', 'thong-tin-eliteid', r'(?i)eliteid|elite\s+industrial|0317379595|Mộc Gia',
     'Nội dung SolarOn không hiển thị thông tin EliteID (tên, tên pháp nhân, địa chỉ, MST, email @eliteid) – chỉ ghi Hotline 056 395 9999 và solaron.vn.'),
    ('LỖI', 'zalo', r'Zalo\s*:?\s*0\d{2}', 'Không ghi “Zalo” cạnh số – viết “Hotline 056 395 9999”.'),
    ('LỖI', 'gradient', r'(linear|radial|conic)-gradient\((?![^)]*transparent\s+\d+%\s*,\s*var\(--so-gold)',
     'Không gradient (ngoại lệ duy nhất: vệt bút dạ Sun Gold sau con số).'),
    ('LỖI', 'svg-gradient', r'<(linearGradient|radialGradient)\b', 'Không gradient trong SVG.'),
    ('CẢNH BÁO', 'do-bong', r'(box-shadow|text-shadow|filter:\s*drop-shadow)[^;]*;', 'Không đổ bóng trên logo, chữ, khối hero; bóng thẻ chỉ rất nhẹ.'),
    ('LỖI', 'chu-trang-nut-xanh', r'background(-color)?:\s*#00CB6E[^}]*?color:\s*#(fff|FFF|ffffff|FFFFFF)\b',
     'Nút xanh phải chữ Navy #071B49 (chữ trắng chỉ 2,2:1).'),
    ('CẢNH BÁO', 'xanh-lam-chu', r'(?<![-\w])color:\s*#00CB6E',
     'Tropical Green làm chữ chỉ được trên nền tối; nền sáng dùng Leaf #007543.'),
    ('LỖI', 'font-la', r"(font-family[:=]\s*[\"']?[^;\"'>]*|family=)(Bricolage|BricoMid|Plus.Jakarta|Fraunces|Montserrat|Poppins|Roboto|Inter\b)",
     'Chỉ dùng Be Vietnam Pro (bỏ Bricolage từ v1.2).'),
    ('LỖI', 'khep-chu', r'letter-spacing:\s*-(0?\.0[2-9]|0?\.[1-9]|[1-9])\d*em', 'Khép chữ tối đa −0,01 em (râu ư, ơ dính chữ sau).'),
    ('LỖI', 'nghieng-tieu-de', r'h[12][^{]*\{[^}]*font-style:\s*italic', 'Không chữ nghiêng cho tiêu đề.'),
    ('LỖI', 'logo-cu', r'SOLARON_(Primary|White)_\d+px', 'Kiểm tra: file logo cũ – đảm bảo đã thay bằng logo chữ thường.'),
    ('LỖI', 'tick-san', r'<input[^>]*type="checkbox"[^>]*\bchecked\b', 'Ô đồng ý liên hệ không được tick sẵn.'),
    ('CẢNH BÁO', 'tiet-kiem', r'[Tt]iết kiệm (đến |tới )?100\s?%', 'Không hứa tiết kiệm 100% – ghi số “ước tính” kèm quy mô hệ.'),
    ('CẢNH BÁO', 'doc-quyen', r'(đại lý chính thức|phân phối độc quyền|rẻ nhất)', 'Chỉ dùng khi có văn bản của hãng; không “rẻ nhất”.'),
]


def lint(path):
    s = Path(path).read_text(encoding='utf-8', errors='ignore')
    issues = []
    for lvl, code, rx, msg in RULES:
        for m in re.finditer(rx, s, re.S):
            line = s.count('\n', 0, m.start()) + 1
            if code == 'ten-thuong-hieu' and re.search(r'(src|href|url)\s*[=(]\s*["\']?[^"\']*$', s[max(0, m.start() - 120):m.start()]):
                continue  # tên file
            issues.append((lvl, code, line, m.group(0)[:60].replace('\n', ' '), msg))
    for m in re.finditer(r'056\s?395\s?9999', s):
        if 'otline' not in s[max(0, m.start() - 160):m.start()]:
            issues.append(('CẢNH BÁO', 'hotline', s.count('\n', 0, m.start()) + 1, m.group(0), 'Số liên hệ nên đi với chữ “Hotline”.'))
    return issues


if __name__ == '__main__':
    bad = 0
    for p in sys.argv[1:]:
        for lvl, code, line, frag, msg in lint(p):
            bad += lvl == 'LỖI'
            print(f'{p}:{line}: [{lvl}] {code}: {msg}  «{frag}»')
    print(f'\n{bad} lỗi.' if bad else 'Không thấy lỗi theo luật tự động. Vẫn phải soi mắt: dấu tiếng Việt, logo, ảnh.')
    sys.exit(1 if bad else 0)
