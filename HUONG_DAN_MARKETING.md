# Hướng dẫn cho đội Marketing – làm content và visual SolarOn

Repo này là **nguồn chuẩn duy nhất** của thương hiệu SolarOn (Brand Guideline 2027, v1.2). Làm bài, ảnh, video, trang web hay ấn phẩm in đều lấy từ đây.

## 1. Lấy gì ở đâu

| Cần | Ở đâu |
|---|---|
| Đọc quy chuẩn đầy đủ | `guideline/SolarOn_Brand_Guideline_Manual_2027_ngang.pdf` (hoặc bản dọc) |
| Logo, icon, favicon | `logo/` – chỉ dùng file gốc, không vẽ lại, không gõ bằng font |
| Font | `fonts/1_Be_Vietnam_Pro` – **font duy nhất** của thương hiệu |
| 43 khuôn dựng sẵn: bài 4:5, carousel, đánh giá của khách, vuông, nhiều ảnh, hoá đơn trước/sau, hỏi đáp bình luận, quảng cáo Meta, story, bìa Reels, thumbnail | `templates/visual/` – xem `00_bang_khuon_visual.png` |
| Mẫu brief | `templates/BRIEF_MAU.md` |
| Màu, cỡ chữ cho dev | `tokens/tokens.json`, `tokens/brand.css` |

## 2. Quy trình làm một visual (10–15 phút)

```
Brief  →  Claude hỏi lại (nếu thiếu, ≤ 5 câu)  →  Đề xuất 2–3 mã khuôn + tiêu đề
      →  Chốt khuôn  →  Dựng từ templates/visual  →  Tự kiểm (checklist)  →  Duyệt  →  Đăng
```

**Cài Claude trước khi bắt đầu:** làm theo [`HUONG_DAN_CLAUDE.md`](HUONG_DAN_CLAUDE.md) (cài skill SolarOn, tạo Project nối GitHub).

1. **Brief**: điền `templates/BRIEF_MAU.md`, hoặc nhắn một câu tự nhiên cho Claude.
2. **Hỏi đáp**: thiếu thông tin thì Claude hỏi một lượt, tối đa 5 câu, có lựa chọn sẵn để chọn nhanh.
3. **Đề xuất**: Claude trả về khuôn chính, phương án 2, lý do, khổ, nền, hai lựa chọn tiêu đề, nguồn con số, ảnh nên dùng, lời mời.
4. **Dựng**: mở file khuôn đúng mã, thay chữ và ảnh. Hoặc nhờ Claude dựng và xuất PNG.
5. **Kiểm**: chạy checklist ở mục 4, soi dấu tiếng Việt ở cỡ thật.
6. **Duyệt**: gửi người duyệt thương hiệu kèm mã khuôn và nguồn của từng con số.

## 3. Cách nhờ Claude

Trong Project “SolarOn & EliteID” (hoặc Claude Code mở repo này), Claude tự dùng skill `solaron-brand-design`. Nhắn kiểu:

- “Làm bài FB về pin lưu trữ chạy được bao lâu khi mất điện, chưa có ảnh.”
- “Đề xuất visual cho bài công trình nhà anh Tuấn, có 5 ảnh, anh đồng ý trích câu ‘cúp điện cả khu nhà mình vẫn bình thường’.”
- “Thumbnail YouTube cho video Hỏi đáp mái nhà #4: mái tôn có lắp được không.”
- “Ba bài gần nhất là T1, K1, U1 – bài tiếp theo nên dùng khuôn nào?”
- “Có 5 ảnh công trình nhà chị Lan ở Long Biên, làm bài nhiều ảnh cho Facebook.”
- “Làm bản vuông cho Zalo OA của bài tiết kiệm vừa rồi.”
- “Chạy quảng cáo Meta cho combo biệt thự, cần đủ các khổ.”
- “Khách hỏi dưới bình luận: mái tôn có lắp được không – làm thẻ trả lời.”
- “Duyệt giúp ảnh này theo chuẩn thương hiệu” (gửi kèm ảnh).

Khi brief trái quy chuẩn, Claude sẽ nói rõ luật nào và đưa cách làm đúng.

## 4. Mười điều bài nào cũng phải đúng

1. Logo chữ thường `solaron` từ file gốc. Trong câu chữ viết **SolarOn**.
2. Không thêm dòng “ĐIỆN MẶT TRỜI · PIN LƯU TRỮ” dưới logo, trừ khi chủ thương hiệu yêu cầu.
3. Liên hệ ghi **“Hotline 056 395 9999”**, không ghi “Zalo”. **Không hiển thị thông tin EliteID** (tên, tên pháp nhân, địa chỉ, MST, email @eliteid).
4. Chỉ dùng font **Be Vietnam Pro**. Tiêu đề đậm 800, dưới 10 chữ.
5. Xanh Tropical Green không làm chữ trên nền sáng; nút xanh thì chữ Navy.
6. Không gradient, đổ bóng, phát sáng.
7. Sun Gold chỉ cho **một** con số hoặc **một** ưu đãi mỗi bài.
8. Số tiết kiệm ghi “ước tính” kèm quy mô hệ. Giá ghi “niêm yết, đã gồm VAT”. Chính sách ghi tên văn bản.
9. Ảnh thật trước. Ảnh hãng ghi nơi chụp. Ảnh AI chỉ cho bài kiến thức chung, ghi “ảnh minh hoạ”. Người trong ảnh và chủ nhà đã đồng ý.
10. Không vẽ nút bấm giả trên ảnh tĩnh. Lời mời là một câu chữ.

Nhịp feed: không hai bài cùng khuôn cạnh nhau; ba bài có ít nhất một bài công trình thật; bài ưu đãi và bài vàng mỗi loại tối đa một trên ba bài.

## 5. Khi gặp trường hợp quy chuẩn chưa nói tới

Không tự đặt quy tắc mới. Hỏi người duyệt thương hiệu. Quy tắc mới chỉ có hiệu lực khi được cập nhật vào manual, `tokens/` và skill trong repo này.
