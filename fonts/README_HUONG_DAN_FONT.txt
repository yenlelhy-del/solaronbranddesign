BỘ FONT THƯƠNG HIỆU SolarOn – Brand Guideline 2027
=====================================================

Hai font, đều miễn phí (giấy phép SIL Open Font License 1.1, dùng thương mại được),
đủ bộ dấu tiếng Việt. File giấy phép OFL.txt nằm trong từng thư mục.

1_Be_Vietnam_Pro/            FONT NỘI DUNG
  18 file: 9 độ đậm (Thin 100 → Black 900) × thường và nghiêng.
  Dùng: đoạn văn, chú thích, nhãn, bảng, chữ nhỏ, dòng mô tả dưới logo.
  Độ đậm hay dùng: Regular 400 (nội dung), SemiBold 600 (nhãn, chữ hoa),
  Bold 700 (nhấn trong đoạn văn).

2_Bricolage_Grotesque/       FONT NHẤN
  Static_48pt_dung_cho_SolarOn/   CÀI BỘ NÀY
      Regular, Medium, SemiBold, Bold, ExtraBold ở cỡ quang học 48pt
      – đúng bản quy định trong manual. Tên font hiện trong phần mềm:
      “Bricolage Grotesque 48pt”.
      Dùng: tiêu đề (ExtraBold 800), tiêu đề mục và nút (Bold 700), con số.
  Variable/                        cho Figma, web, Illustrator có trục biến thiên
      Đặt trục Optical size = 48, Width = 100, Weight = 700 hoặc 800.
  Static_goc_cua_hang/             bản tĩnh gốc của tác giả (12pt, mặc định, 96pt,
      Condensed). KHÔNG dùng 96pt và Condensed cho SolarOn (râu chữ ư, ơ
      và dấu chồng bị chật). Giữ để tham khảo.

Kiem_tra_font.png            ảnh mẫu dựng bằng chính các file trong gói này.

CÀI ĐẶT
-------
macOS:   chọn các file .ttf → nhấp đúp → Install Font (hoặc kéo vào Font Book).
Windows: chọn các file .ttf → chuột phải → Install for all users.
Figma:   cài vào máy rồi mở lại Figma (hoặc dùng bản Google Fonts có sẵn trong Figma;
         với Bricolage chọn Optical size 48).
Canva:   Canva có sẵn “Be Vietnam Pro”. Bricolage: Brand Kit → Upload font → tải các
         file trong Static_48pt_dung_cho_SolarOn.
Web:     dùng Google Fonts:
  <link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;600;700&family=Bricolage+Grotesque:opsz,wght@12..96,700..800&display=swap" rel="stylesheet">
  h1,h2,.number,.button { font-family:'Bricolage Grotesque',sans-serif; font-variation-settings:"opsz" 48; }
  body { font-family:'Be Vietnam Pro',sans-serif; }

QUY TẮC NHANH (chi tiết ở manual, mục 5)
---------------------------------------
- Bricolage chỉ từ 32 px trên màn hình, từ 18 pt khi in; nhỏ hơn dùng Be Vietnam Pro.
- Không khép khoảng chữ Bricolage; không viết hoa câu dài bằng Bricolage.
- Không quá hai độ đậm trên một trang; không dùng chữ nghiêng cho tiêu đề.
- Soi chữ ư, ơ và dấu chồng (ẫ, ổ, ể) ở cỡ thật trước khi đăng hoặc in.
- Logo là hình vẽ: không gõ lại logo bằng bất kỳ font nào; lấy từ solaron_Logo_Pack.

NGUỒN
-----
Be Vietnam Pro: github.com/google/fonts (ofl/bevietnampro), tác giả Be Vietnam Pro Project.
Bricolage Grotesque: github.com/ateliertriay/bricolage. Bản 48pt tĩnh được tạo từ file
Variable gốc (trục opsz 48), giữ nguyên giấy phép OFL.
