# SolarOn Brand Design – Guideline 2027

Nguồn chuẩn duy nhất cho nhận diện thương hiệu **SolarOn** (điện mặt trời · pin lưu trữ): nguyên tắc, file gốc, token và skill thiết kế cho đội marketing, agency và AI agent.

> Bản chốt: [`guideline/SolarOn_Brand_Guideline_Manual_2027.pdf`](guideline/SolarOn_Brand_Guideline_Manual_2027.pdf) (khổ dọc) và [`..._ngang.pdf`](guideline/SolarOn_Brand_Guideline_Manual_2027_ngang.pdf) (khổ ngang) – v1.2, 11/2026 (một font duy nhất: Be Vietnam Pro).
> Khi có chỗ khác nhau, PDF là bản thắng. Trường hợp không có trong guideline: hỏi người duyệt thương hiệu, không tự đặt quy tắc.

> **Đội marketing bắt đầu ở đây:** [`HUONG_DAN_MARKETING.md`](HUONG_DAN_MARKETING.md) – quy trình brief → hỏi đáp → chọn khuôn → dựng → duyệt, cách nhờ Claude, 10 điều bài nào cũng phải đúng.
>
> **Cài cho Claude cá nhân:** [`HUONG_DAN_CLAUDE.md`](HUONG_DAN_CLAUDE.md) – cài skill (`claude/solaron-brand-design.zip`), tạo Project nối GitHub.
>
> **Muốn sửa hoặc thêm gì:** gửi yêu cầu thay đổi theo [`HUONG_DAN_GUI_THAY_DOI.md`](HUONG_DAN_GUI_THAY_DOI.md) – chủ thương hiệu duyệt mới vào bản chuẩn.

## Có gì trong repo

| Thư mục | Nội dung |
|---|---|
| `guideline/` | Manual 2027: PDF (bàn giao), `.md`, `.txt`, 23 bảng minh hoạ độ phân giải cao |
| `logo/` | Bộ logo chính thức: `01_Logo`, `02_Logo_kem_mo_ta`, `03_Icon` + `Favicon` – SVG, PDF, EPS, PNG nền trong suốt 1000/3000/6000 px |
| `fonts/` | Be Vietnam Pro (18 file), giấy phép OFL, hướng dẫn cài – font duy nhất của thương hiệu |
| `templates/` | **43 khuôn visual dựng sẵn** theo mã (K1–K4, T1, C1, U1, S1–S4, A1–A2, B1–B2, E1–E3, H1–H2, P1–P4, ST1–4, R1–4, Q1–4, G1–3, AD1, Y1–3) – SVG chỉnh được + ảnh mẫu; `BRIEF_MAU.md` |
| `tokens/` | `tokens.json` (màu, cặp tương phản, font, cỡ chữ, logo, khổ), `brand.css` (biến CSS + luật nền tảng) |
| `skills/solaron-brand-design/` | **Skill thiết kế** cho Claude và agent: `SKILL.md`, `references/` theo từng hạng mục (gồm `brief-flow.md`: hỏi đáp brief và chọn khuôn), `assets/` (logo SVG, vòng nút nguồn, ảnh mẫu khuôn `formats/`), `scripts/` (lint, tương phản, vòng nút nguồn) |
| `web/` | Mã tham chiếu áp guideline lên solaron.vn (`brand2027_reference.py`) |

## Dùng nhanh

```bash
# soát lỗi nhận diện trong một trang/bài
python3 skills/solaron-brand-design/scripts/brand_lint.py path/to/page.html
# kiểm tra tương phản
python3 skills/solaron-brand-design/scripts/contrast_check.py Leaf White
# chèn vòng nút nguồn (đúng glyph chữ o của logo) vào SVG
python3 skills/solaron-brand-design/scripts/power_ring.py 960 840 190 '#12306E'
```

**Claude Code:** mở repo này là skill tự nạp (`.claude/skills/solaron-brand-design`).
**Claude.ai / agent khác:** nạp thư mục `skills/solaron-brand-design` như một skill, hoặc đưa `SKILL.md` vào system prompt.

## Bảng tra nhanh

- **Logo:** chữ thường `solaron`, chữ o thứ hai là nút nguồn. Văn bản viết **SolarOn**.
- **Dòng mô tả:** ĐIỆN MẶT TRỜI · PIN LƯU TRỮ – mặc định không dùng, logo đứng một mình; chỉ thêm khi chủ thương hiệu yêu cầu
- **Màu:** Deep Navy `#071B49` · Tropical Green `#00CB6E` · Cloud `#F7F8FA` · Steel `#3A4660` · Line `#E2E6EE` · Midnight `#030D26` · Leaf `#007543` · Mint `#DDF7EA` · Sky `#CFE8FF` · Sand `#F7F1E6` · Sun Gold `#FFC447` · Mist `#C9D2E3`
- **Font:** chỉ Be Vietnam Pro – 800 tiêu đề lớn, con số · 700 tiêu đề mục, nút · 600 nhãn · 400 nội dung (bỏ Bricolage từ v1.2)
- **Liên hệ:** Hotline 056 395 9999 · solaron.vn (không ghi Zalo)
- **Khẩu hiệu:** Nhà vẫn sáng khi lưới điện tắt.
- **Khổ:** feed 1080 × 1350 · story 1080 × 1920 · thumbnail 1280 × 720 · danh thiếp 90 × 54 mm

---
Lưu hành nội bộ và đối tác. Logo và nhận diện SolarOn thuộc sở hữu SolarOn; font theo giấy phép SIL OFL 1.1.
