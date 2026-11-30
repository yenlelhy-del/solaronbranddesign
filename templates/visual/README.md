# Khuôn visual SolarOn (Be Vietnam Pro, guideline v1.2)

21 khuôn dựng sẵn, mỗi file một mã. Xem toàn bộ: `00_bang_khuon_visual.png`. Chọn khuôn theo nội dung: `skills/solaron-brand-design/references/brief-flow.md`.

| Mã | File | Dùng cho |
|---|---|---|
| K1 | `K1_kien-thuc_bia-carousel.svg` | Kiến thức, câu hỏi khách hay hỏi – bìa carousel, nền Mint |
| T1 | `T1_tiet-kiem_con-so.svg` | Một con số tiết kiệm, nền Navy |
| C1 | `C1_cong-trinh_cau-noi-chu-nha.svg` | Công trình thật + câu nói chủ nhà, nền Sand |
| U1 | `U1_uu-dai_ba-buoc.svg` | Ưu đãi ba bước, nền trắng |
| S1–S4 | `S*_so-lieu_*.svg` | Series con số: Sun Gold + ảnh, Navy + ảnh, trắng + ảnh, giá điện/giờ |
| A1–A2 | `A*_anh-that_*.svg` | Bài ảnh thật: ưu đãi khảo sát, hỏi đáp mái nhà |
| P1–P4 | `P*_san-pham_*.svg` | Sản phẩm dùng ảnh hãng: một thiết bị, bộ đôi, thông số, ảnh lắp đặt |
| ST1–ST2 | `ST*_story_*.svg` | Story 1080 × 1920 |
| R1–R2 | `R*_shorts_*.svg` | Bìa Shorts / Reels 1080 × 1920 |
| Y1–Y3 | `Y*_youtube_*.svg` | Thumbnail YouTube 1280 × 720 |

## Cách dùng

- **Figma:** kéo file `.svg` vào canvas (giữ cả thư mục `images/` và hai file logo cạnh file khuôn). Cài font Be Vietnam Pro trước khi mở.
- **Illustrator / Inkscape:** mở trực tiếp file `.svg`.
- **Canva:** tải ảnh xuất PNG của khuôn làm nền tham chiếu, dựng lại chữ bằng Be Vietnam Pro (Canva có sẵn), logo lấy từ `/logo`.

## Giữ nguyên khi sửa

Lề 80 px · chân bài (vạch mảnh, logo trái, “Hotline 056 395 9999” phải) · màu nền của khuôn · logo từ file gốc · vòng nút nguồn tối đa một lần, cắt mép · lời mời là chữ, không vẽ nút · tiêu đề < 10 chữ, ≤ 4 dòng, không thu cỡ dưới 92 px.

Ảnh trong `images/` là **ảnh mẫu**: thay bằng ảnh công trình thật đã được chủ nhà đồng ý, hoặc ảnh hãng có ghi nơi chụp.

Xuất PNG đúng khổ (≥ 1080 px), soi dấu tiếng Việt ở cỡ thật, chạy `python3 skills/solaron-brand-design/scripts/brand_lint.py <file>`.
