# Khuôn visual SolarOn (Be Vietnam Pro, guideline v1.2)

43 khuôn dựng sẵn, mỗi file một mã. Xem toàn bộ: `00_bang_khuon_visual.png`. Chọn khuôn theo nội dung: `skills/solaron-brand-design/references/brief-flow.md`.

| Mã | File | Dùng cho |
|---|---|---|
| K1 | `K1_kien-thuc_bia-carousel.svg` | Kiến thức, câu hỏi khách hay hỏi – bìa carousel, nền Mint |
| K2–K4 | `K*_carousel_*.svg` | Carousel: trang trong chỉ chữ, trang trong có ảnh, trang kết tóm tắt |
| B1–B2 | `B*_hoa-don_*.svg` | Hoá đơn trước / sau khi lắp (4:5, vuông) – chỉ hoá đơn thật, chủ nhà đồng ý |
| E1–E3 | `E*_danh-gia_*.svg` | Đánh giá của khách (4:5): ảnh khách + câu nói (E1) · ảnh dự án + thông số hiệu suất (E2) · cả hai (E3) – ảnh, câu nói, số liệu thật, khách đồng ý bằng văn bản |
| H1–H2 | `H*_hoi-dap-binh-luan_*.svg` | Thẻ hỏi đáp trả lời bình luận (vuông, 4:5) |
| AD1 | `AD1-n_quang-cao_4-kho.svg` | Quảng cáo Meta một thông điệp: 1:1, 4:5, 9:16 (chừa 270/672/65 px), 1.91:1 |
| T1 | `T1_tiet-kiem_con-so.svg` | Một con số tiết kiệm, nền Navy |
| C1 | `C1_cong-trinh_cau-noi-chu-nha.svg` | Công trình thật + câu nói chủ nhà, nền Sand |
| U1 | `U1_uu-dai_ba-buoc.svg` | Ưu đãi ba bước, nền trắng |
| S1–S4 | `S*_so-lieu_*.svg` | Series con số: Sun Gold + ảnh, Navy + ảnh, trắng + ảnh, giá điện/giờ |
| A1–A2 | `A*_anh-that_*.svg` | Bài ảnh thật: ưu đãi khảo sát, hỏi đáp mái nhà |
| P1–P4 | `P*_san-pham_*.svg` | Sản phẩm dùng ảnh hãng: một thiết bị, bộ đôi, thông số, ảnh lắp đặt |
| ST1–ST4 | `ST*_story_*.svg` | Story 1080 × 1920: Midnight mất điện, ảnh thật, **trắng tối giản (ST3)**, **Sand con số + ảnh vòm (ST4)** |
| R1–R4 | `R*_shorts_*.svg` | Bìa Shorts / Reels 1080 × 1920: Navy, Sun Gold, **trắng khung ảnh (R3)**, **Mint ảnh tròn (R4)** |
| Q1–Q4 | `Q*_vuong_*.svg` | Ảnh vuông 1080 × 1080 cho Zalo OA, Facebook: kiến thức, con số, công trình, ưu đãi |
| G1–G3 | `G*-n_nhom-*.svg` | Bộ ảnh nhóm Facebook cho series công trình: 3 ảnh dọc 4:5, 4 ảnh vuông, 5 cảnh công trình (ảnh 1 là bìa) |
| Y1–Y3 | `Y*_youtube_*.svg` | Thumbnail YouTube 1280 × 720 |

## Cách dùng

- **Figma:** kéo file `.svg` vào canvas (giữ cả thư mục `images/` và hai file logo cạnh file khuôn). Cài font Be Vietnam Pro trước khi mở.
- **Illustrator / Inkscape:** mở trực tiếp file `.svg`.
- **Canva:** tải ảnh xuất PNG của khuôn làm nền tham chiếu, dựng lại chữ bằng Be Vietnam Pro (Canva có sẵn), logo lấy từ `/logo`.

## Giữ nguyên khi sửa

Lề 80 px · chân bài (vạch mảnh, logo trái, “Hotline 056 395 9999” phải) · màu nền của khuôn · logo từ file gốc · vòng nút nguồn tối đa một lần, cắt mép · lời mời là chữ, không vẽ nút · tiêu đề < 10 chữ, ≤ 4 dòng, không thu cỡ dưới 92 px.

Ảnh trong `images/` là **ảnh mẫu**: thay bằng ảnh công trình thật đã được chủ nhà đồng ý, hoặc ảnh hãng có ghi nơi chụp.

Xuất PNG đúng khổ (≥ 1080 px), soi dấu tiếng Việt ở cỡ thật, chạy `python3 skills/solaron-brand-design/scripts/brand_lint.py <file>`.

## Lộ trình khuôn bổ sung (đề xuất, chờ duyệt)

**Đợt 2 – đã làm (11/2026):** K2–K4 carousel, AD1 quảng cáo 4 khổ, B1–B2 hoá đơn trước/sau, H1–H2 hỏi đáp bình luận.

**Đợt 3 – đã làm (11/2026):** E1–E3 đánh giá của khách.

**Đợt 4 – kênh và video**
5. Ảnh bìa Facebook Page, Zalo OA, kênh YouTube (vùng an toàn cho điện thoại), avatar từ icon nút nguồn.
6. Bộ video: khung phụ đề, thanh tên (kỹ thuật viên, công trình), intro và outro 2–3 giây.
8. Banner sự kiện, livestream; poster A4/A3 và voucher in.
