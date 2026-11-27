## 5. Typography

SolarOn dùng **hai font, mỗi font một vai**. Cả hai miễn phí trên Google Fonts, đủ bộ dấu tiếng Việt.

- **Bricolage Grotesque** (font nhấn): tiêu đề, con số, nút bấm. Tạo dấu ấn riêng.
- **Be Vietnam Pro** (font nội dung): đoạn văn, chú thích, nhãn, bảng, mọi chữ nhỏ. Dấu tiếng Việt rõ nhất.

Logo là hình vẽ, không dùng font nào và không được gõ lại.

### 5.1 Bảng cỡ chữ

| Vai trò | Font | Độ đậm | Cỡ màn hình | Cỡ in | Ghi chú |
|---|---|---|---|---|---|
| Tiêu đề lớn | Bricolage Grotesque | 800 | 48–96 px | 28–48 pt | Dãn dòng 1,1 |
| Tiêu đề mục | Bricolage Grotesque | 700 | 32–48 px | 18–28 pt | |
| Con số, giá | Bricolage Grotesque | 800 | từ 32 px | từ 18 pt | Đơn vị viết nhỏ bằng Be Vietnam Pro |
| Nút bấm | Bricolage Grotesque | 700 | từ 32 px | từ 18 pt | Chữ Navy trên nền Tropical Green |
| Nội dung | Be Vietnam Pro | 400 | 16–28 px | 10–12 pt | Dãn dòng 1,5–1,6, màu Steel |
| Nhãn | Be Vietnam Pro | 600 | 12–24 px | 8–9 pt | Viết hoa, giãn chữ 0,1 em |

### 5.2 Quy tắc dùng Bricolage Grotesque

1. Chỉ dùng từ 32 px trên màn hình, từ 18 pt khi in. Nhỏ hơn thì dùng Be Vietnam Pro.
2. Giữ khoảng chữ mặc định, **không khép chữ**: râu chữ ư, ơ sẽ dính vào chữ sau.
3. Dùng bản cỡ trung (optical size 48). Không dùng bản 96pt hay bản hẹp (Condensed).
4. Không viết hoa toàn bộ câu dài. Nhãn viết hoa dùng Be Vietnam Pro.
5. Soi chữ ư, ơ và dấu chồng (ẫ, ổ, ể) ở cỡ thật trước khi đăng hoặc in.
6. Không quá hai độ đậm trên một trang; không dùng chữ nghiêng cho tiêu đề.

![Kiểm tra dấu tiếng Việt](../../../guideline/assets/22_kiem_tra_dau.png)

**Cài đặt:** tải từ fonts.google.com (“Bricolage Grotesque”, “Be Vietnam Pro”). Trên web, khai báo trục optical size: `font-variation-settings: "opsz" 48`.

## Ghi chú thực thi

- Font gốc đầy đủ dấu: `/fonts` (Be Vietnam Pro 18 file; Bricolage Grotesque variable + bản tĩnh). Đọc `fonts/README_HUONG_DAN_FONT.txt`.
- Web: `https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,700..800&family=Be+Vietnam+Pro:wght@400;600;700&display=swap` + `font-variation-settings:'opsz' 48; letter-spacing:0`.
- **Nút web, h3, nhãn < 32 px → Be Vietnam Pro 700/600**, không Bricolage (luật 32 px thắng mọi khuôn).
- Render PDF/ảnh bằng WeasyPrint, Chrome headless, rsvg…: khai báo `@font-face` trỏ tới **file TTF đầy đủ**. Font hệ thống/subset thường làm **vỡ dấu tiếng Việt** (ư, ơ, dấu chồng) – lỗi đã từng xảy ra, phải zoom kiểm tra.
- rsvg bỏ qua `textLength`: muốn dòng mô tả rộng đúng bằng logo thì tính `letter-spacing` từ độ rộng glyph đo bằng fontTools.
- Đã thử và **loại**: Plus Jakarta Sans (lỗi dấu tiếng Việt nặng), Fraunces nghiêng (lệch tính cách thương hiệu).
