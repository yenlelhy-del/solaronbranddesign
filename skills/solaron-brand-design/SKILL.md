---
name: solaron-brand-design
description: Thiết kế và đề xuất visual cho mọi ấn phẩm SolarOn đúng Brand Guideline 2027 – hỏi đáp brief, chọn khuôn theo mã (K1–K4, T1, C1, U1, S1–S4, A1–A2, B1–B2, E1–E3, H1–H2, P1–P4, ST1–4, R1–4, Q1–4, G1–3, AD1, Y1–3), logo chữ thường solaron, màu, font Be Vietnam Pro, social, video, website, in ấn. Dùng khi đội content/marketing nhờ làm, đề xuất hoặc duyệt bất kỳ ảnh, bài, thiết kế, trang web nào mang thương hiệu SolarOn.
---

# SolarOn – Brand Design Skill (Guideline 2027 v1.2)

Bản chốt: `guideline/SolarOn_Brand_Guideline_Manual_2027.pdf` (v1.2, khổ dọc) và `..._ngang.pdf` (khổ ngang) ở gốc repo. Khi skill và PDF khác nhau, **PDF thắng**.
Trường hợp guideline không nói tới: **không tự đặt quy tắc mới** – hỏi người duyệt thương hiệu.

## Quy trình làm một ấn phẩm

0. **Hỏi đáp brief → đề xuất khuôn** theo `references/brief-flow.md`: brief đủ thì đề xuất ngay; thiếu thì hỏi **một lượt, tối đa 5 câu, có lựa chọn sẵn**. Luôn trả **2–3 mã khuôn** (chính + phương án 2) kèm lý do, hai lựa chọn tiêu đề, nguồn con số, ảnh nên dùng, lời mời, và ảnh mẫu `assets/formats/<MÃ>.png`. Brief trái luật → nói rõ luật nào và cách làm đúng.
1. Xác định loại ấn phẩm → mở đúng file trong `references/` (bảng dưới). Bài social/story/thumbnail dựng từ `/templates/visual/<MÃ>_…svg`.
2. Lấy logo, icon, vòng nút nguồn **chỉ từ `assets/`** (hoặc `/logo` ở gốc repo). Không vẽ lại, không gõ logo bằng font.
3. Dựng theo khuôn + token (`/tokens/tokens.json`, `/tokens/brand.css`).
4. Chạy `scripts/brand_lint.py <file>` (HTML/CSS/SVG/MD) và `scripts/contrast_check.py` cho các cặp màu mới.
5. Xuất ảnh ra và **soi ở cỡ thật**: dấu ư, ơ, ẫ, ổ, ể; mép logo; tương phản.
6. Soát checklist 9 điểm (`references/checklist.md`) trước khi gửi duyệt.

| Làm gì | Đọc |
|---|---|
| **Nhận brief, hỏi đáp, chọn khuôn visual theo nội dung** | `references/brief-flow.md` + `assets/formats/00_bang_khuon_visual.png` |
| Logo, dòng mô tả, icon, khoảng trống, kích thước | `references/logo.md` |
| Màu, tỷ lệ, cặp chữ–nền | `references/color.md` |
| Font, cỡ chữ, dấu tiếng Việt | `references/typography.md` |
| Vòng nút nguồn, vệt bút dạ, nhãn trắng; ảnh | `references/graphics-imagery.md` |
| Bài social, story, carousel, thumbnail YouTube, Shorts/Reels | `references/social-video.md` |
| Website, landing page, email, Zalo OA | `references/web.md` |
| Danh thiếp, báo giá, biển công trình, đồng phục, xe, tem | `references/print.md` |
| Viết chữ: giọng văn, số, giá, tên thương hiệu | `references/voice-copy.md` |
| Checklist duyệt | `references/checklist.md` |

## 12 luật cứng (không ngoại lệ)

1. **Logo luôn là chữ thường `solaron`** (file gốc). Trong văn bản viết **SolarOn** – không SOLARON, Solaron, Solar On.
2. Chữ **o thứ hai là nút nguồn**. Vạch nguồn chỉ **bằng hoặc nhỉnh hơn x-height** (1,19 X), không bao giờ cao bằng chữ l. Mọi bản trình bày phương án logo phải kèm **dòng kẻ chiều cao** (đỉnh l, đỉnh vạch, x-height, baseline).
3. **Logo đứng một mình, không kèm dòng mô tả** – kể cả bìa, danh thiếp, biển, đồng phục, slide, ảnh bìa. Dòng mô tả **ĐIỆN MẶT TRỜI · PIN LƯU TRỮ** chỉ dùng khi **chủ thương hiệu yêu cầu** cho ấn phẩm đó (một dòng, dưới logo, rộng đúng bằng logo). Không tự thêm.
4. Liên hệ: **“Hotline 056 395 9999”** – không bao giờ ghi “Zalo” cạnh số.
5. **Tropical Green #00CB6E không làm chữ trên nền sáng** → dùng Leaf #007543. Nút xanh thì **chữ Navy**, không chữ trắng.
6. **Không gradient, đổ bóng, ánh kim, phát sáng** trên logo, nền, khối hero.
7. **Sun Gold #FFC447** chỉ cho **một** con số hoặc **một** ưu đãi, < 10% diện tích, chữ trên nó chỉ Navy. Trên nền Sun Gold: logo màu chính trong **nhãn trắng bo tròn**, **tối đa một nhãn tròn mỗi khung**.
8. **Chỉ một font: Be Vietnam Pro** cho mọi chữ – 800 tiêu đề lớn và con số, 700 tiêu đề mục và nút, 600 nhãn, 400 nội dung; tối đa ba độ đậm mỗi trang, khép chữ tối đa −0,01 em, không nghiêng tiêu đề. **Không dùng Bricolage Grotesque** (bỏ từ v1.2 – khách thấy khó đọc) và không font nào khác (không Poppins, Plus Jakarta, Fraunces…).
9. **Vòng nút nguồn phải là đúng glyph chữ o của logo** (`assets/supergraphic/`), tối đa một lần mỗi bài, cắt mép, không đè chữ.
10. **Không vẽ nút giả** (nút bấm, thanh trượt) trên ảnh tĩnh.
11. **Ảnh**: ảnh thật trước. Ảnh AI chỉ cho bài kiến thức chung, ghi “ảnh minh hoạ” – **không** cho công trình, câu nói khách, báo giá. Ảnh hãng (FoxESS, Growatt) **ghi nơi chụp**, không nhận là công trình SolarOn.
12. **Số nào cũng có nguồn**: giá thiết bị = “giá niêm yết, đã gồm VAT”; vật tư, lắp đặt, tiết kiệm = “ước tính” (kèm quy mô hệ); chính sách ghi tên văn bản.

## Chất lượng đầu ra

- Logo, icon: **vector** (SVG/PDF/EPS). PNG chỉ từ bộ gốc (1000/3000/6000 px).
- Ảnh in: tối thiểu ~300 dpi ở khổ thật, ưu tiên 600 dpi cho bảng lớn; ảnh social xuất đúng 1080 px trở lên, không upscale ảnh mờ.
- Font nhúng đủ bộ (file TTF đầy đủ trong `/fonts`), không dùng bản subset làm vỡ dấu.

## Công cụ

- `scripts/brand_lint.py PATH…` – quét HTML/CSS/SVG/MD/TXT tìm vi phạm (SOLARON trong chữ, Zalo, gradient, xanh trên nền sáng, chữ trắng trên nút xanh, dùng Bricolage hoặc font lạ, khép chữ quá −0,01 em, nghiêng tiêu đề).
- `scripts/contrast_check.py FG BG` – tỷ lệ tương phản WCAG; không tham số = in bảng toàn bộ cặp màu thương hiệu.
- `scripts/power_ring.py CX CY R COLOR` – xuất `<g>` SVG vòng nút nguồn đúng glyph để chèn vào thiết kế.
