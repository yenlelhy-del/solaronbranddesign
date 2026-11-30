BỘ FONT THƯƠNG HIỆU SolarOn – Brand Guideline 2027 (v1.2)
==========================================================

Một font duy nhất: BE VIETNAM PRO – miễn phí (giấy phép SIL Open Font License 1.1,
dùng thương mại được), đủ bộ dấu tiếng Việt. Giấy phép: 1_Be_Vietnam_Pro/OFL.txt.

Từ v1.2 (11/2026) bỏ Bricolage Grotesque vì khách thử nghiệm thấy khó đọc.
Không cài, không dùng Bricolage cho ấn phẩm mới.

1_Be_Vietnam_Pro/
  18 file: 9 độ đậm (Thin 100 → Black 900) × thường và nghiêng.
  Độ đậm dùng cho SolarOn:
    ExtraBold 800  tiêu đề lớn, con số, giá
    Bold 700       tiêu đề mục, nút bấm, nhấn trong đoạn văn
    SemiBold 600   nhãn, chữ hoa ngắn
    Regular 400    nội dung, chú thích
  Không dùng chữ nghiêng cho tiêu đề.

Kiem_tra_font.png            ảnh kiểm tra dấu tiếng Việt dựng bằng chính các file này.

CÀI ĐẶT
-------
macOS:   chọn các file .ttf → nhấp đúp → Install Font (hoặc kéo vào Font Book).
Windows: chọn các file .ttf → chuột phải → Install for all users.
Figma:   có sẵn “Be Vietnam Pro” (Google Fonts) hoặc cài vào máy rồi mở lại Figma.
Canva:   có sẵn “Be Vietnam Pro”.
Web:
  <link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;600;700;800&display=swap" rel="stylesheet">
  body { font-family:'Be Vietnam Pro',sans-serif; }
  h1,h2 { font-weight:800; }  h3,.button { font-weight:700; }

QUY TẮC NHANH (chi tiết ở manual, mục 5)
---------------------------------------
- Chỉ dùng Be Vietnam Pro; tối đa ba độ đậm trên một trang hoặc một bài.
- Tiêu đề lớn khép chữ tối đa −1% (−0,01 em); không khép hơn.
- Không viết hoa câu dài; không dùng chữ nghiêng cho tiêu đề.
- Soi chữ ư, ơ và dấu chồng (ẫ, ổ, ể) ở cỡ thật trước khi đăng hoặc in.
- Xuất PDF/ảnh: dùng file TTF đầy đủ trong thư mục này, không dùng bản cắt nhỏ (subset).
- Logo là hình vẽ: không gõ lại logo bằng bất kỳ font nào; lấy từ solaron_Logo_Pack.

NGUỒN
-----
Be Vietnam Pro: github.com/google/fonts (ofl/bevietnampro), tác giả Be Vietnam Pro Project.
