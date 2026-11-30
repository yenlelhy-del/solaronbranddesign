## 5. Typography

SolarOn dùng **một họ font duy nhất: Be Vietnam Pro**, cho cả tiêu đề, con số, nút bấm lẫn nội dung. Font miễn phí trên Google Fonts, đủ bộ dấu tiếng Việt, dấu rõ nhất ở cả cỡ lớn lẫn cỡ nhỏ. Thứ bậc chữ tạo bằng **cỡ chữ và độ đậm**, không bằng font khác.

Từ phiên bản 1.2 (11/2026) bỏ Bricolage Grotesque: thử nghiệm với khách hàng cho thấy font này khó đọc. Tài liệu, mẫu thiết kế và website cũ dùng Bricolage phải chuyển sang Be Vietnam Pro.

Logo là hình vẽ, không dùng font nào và không được gõ lại.

### 5.1 Bảng cỡ chữ

| Vai trò | Font | Độ đậm | Cỡ màn hình | Cỡ in | Ghi chú |
|---|---|---|---|---|---|
| Tiêu đề lớn | Be Vietnam Pro | 800 | 48–96 px | 28–48 pt | Dãn dòng 1,1–1,15 |
| Tiêu đề mục | Be Vietnam Pro | 700 | 24–48 px | 16–28 pt | Dãn dòng 1,2 |
| Con số, giá | Be Vietnam Pro | 800 | từ 32 px | từ 18 pt | Đơn vị viết nhỏ, độ đậm 600 |
| Nút bấm | Be Vietnam Pro | 700 | 16–20 px | – | Chữ Navy trên nền Tropical Green |
| Nội dung | Be Vietnam Pro | 400 | 16–28 px | 10–12 pt | Dãn dòng 1,5–1,6, màu Steel |
| Nhãn | Be Vietnam Pro | 600 | 12–24 px | 8–9 pt | Viết hoa, giãn chữ 0,1 em |

### 5.2 Quy tắc dùng chữ

1. Chỉ dùng Be Vietnam Pro. Không thêm font thứ hai cho tiêu đề hay trang trí.
2. Tối đa ba độ đậm trên một trang hoặc một bài: thường là 800 hoặc 700 cho tiêu đề, 600 cho nhãn, 400 cho nội dung.
3. Tiêu đề lớn có thể khép chữ nhẹ, tối đa −1% (−0,01 em). Không khép hơn: râu chữ ư, ơ sẽ dính vào chữ sau.
4. Không viết hoa toàn bộ câu dài. Chỉ nhãn ngắn mới viết hoa.
5. Không dùng chữ nghiêng cho tiêu đề.
6. Soi chữ ư, ơ và dấu chồng (ẫ, ổ, ể) ở cỡ thật trước khi đăng hoặc in.

![Kiểm tra dấu tiếng Việt](../../../guideline/assets/22_kiem_tra_dau.png)

**Cài đặt:** tải “Be Vietnam Pro” từ fonts.google.com, đủ 400, 600, 700, 800. Khi xuất PDF hoặc ảnh, dùng file TTF đầy đủ trong thư mục `fonts/`; bản font cắt nhỏ (subset) dễ làm vỡ dấu tiếng Việt.

## Ghi chú thực thi

- Font gốc đầy đủ dấu: `/fonts/1_Be_Vietnam_Pro` (18 file). Đọc `fonts/README_HUONG_DAN_FONT.txt`.
- Web: `<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;600;700;800&display=swap" rel="stylesheet">`; `h1,h2` 800, `h3` và nút 700, nhãn 600, nội dung 400. **Không nạp Bricolage Grotesque.**
- Render PDF/ảnh bằng WeasyPrint, Chrome headless, rsvg…: khai báo `@font-face` trỏ tới **file TTF đầy đủ**. Font hệ thống/subset thường làm **vỡ dấu tiếng Việt** (ư, ơ, dấu chồng) – lỗi đã từng xảy ra, phải zoom kiểm tra.
- rsvg bỏ qua `textLength`: muốn dòng mô tả rộng đúng bằng logo thì tính `letter-spacing` từ độ rộng glyph đo bằng fontTools.
- Đã thử và **loại**: Bricolage Grotesque (v1.0–1.1; khách thử nghiệm thấy khó đọc, bỏ từ v1.2), Poppins/SVN-Poppins (đủ dấu nhưng rộng hơn ~10–15%, tiêu đề dễ xuống dòng; bản Google Fonts thiếu dấu tiếng Việt), Plus Jakarta Sans (lỗi dấu tiếng Việt nặng), Fraunces nghiêng (lệch tính cách thương hiệu).
