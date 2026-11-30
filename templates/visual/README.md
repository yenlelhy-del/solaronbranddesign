# Khuôn visual SolarOn (Be Vietnam Pro, guideline v1.2)

32 khuôn dựng sẵn, mỗi file một mã. Xem toàn bộ: `00_bang_khuon_visual.png`. Chọn khuôn theo nội dung: `skills/solaron-brand-design/references/brief-flow.md`.

| Mã | File | Dùng cho |
|---|---|---|
| K1 | `K1_kien-thuc_bia-carousel.svg` | Kiến thức, câu hỏi khách hay hỏi – bìa carousel, nền Mint |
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

**Đợt 2 – dùng hằng tuần**
1. Trang trong carousel cho K1: slide 2–4 (một ý mỗi slide, số thứ tự Leaf) và slide kết (tóm tắt + lời mời).
2. Bộ quảng cáo Meta một thông điệp, ba khổ: 1:1, 4:5, 9:16, thêm 1.91:1 cho bài chia sẻ link.
3. Trước / sau hoá đơn điện: hai cột tháng trước và sau lắp, ghi tháng, quy mô hệ, “ước tính” hoặc số trên hoá đơn thật đã được chủ nhà đồng ý.
4. Thẻ hỏi đáp trả lời bình luận: câu hỏi của khách (ẩn tên) + trả lời ngắn của kỹ sư.

**Đợt 3 – kênh và video**
5. Ảnh bìa Facebook Page, Zalo OA, kênh YouTube (vùng an toàn cho điện thoại), avatar từ icon nút nguồn.
6. Bộ video: khung phụ đề, thanh tên (kỹ thuật viên, công trình), intro và outro 2–3 giây.
7. Bài đánh giá của khách có ảnh chân dung – chỉ khi khách đồng ý bằng văn bản.
8. Banner sự kiện, livestream; poster A4/A3 và voucher in.
