# Dùng Claude cá nhân với bộ nhận diện SolarOn

Mục tiêu: Claude của từng người làm content, thiết kế đều nắm luật thương hiệu SolarOn. Nhờ làm bài, ảnh, story hay quảng cáo là Claude hỏi brief, đề xuất đúng mã khuôn và soát luật giúp. Mỗi người làm **Bước 1** (bắt buộc) và **Bước 2**. **Bước 3** dành cho người quen dùng Claude Code.

---

## Bước 1 – Cài skill SolarOn vào tài khoản Claude (5 phút, bắt buộc)

Skill là bộ hướng dẫn Claude tự dùng mỗi khi việc liên quan tới SolarOn, ở mọi cuộc trò chuyện.

1. Tải file **`claude/solaron-brand-design.zip`** trong repo về máy: mở file trên GitHub → bấm **Download raw file** (biểu tượng tải xuống). **Không giải nén.**
2. Vào claude.ai (hoặc app Claude trên máy tính) → **Settings → Capabilities**: bật **Code execution and file creation** (tên mới: *Create and edit files*).
3. Vào **Customize → Skills** → **Upload skill** → chọn file zip vừa tải.
4. Bật công tắc cạnh skill **solaron-brand-design**.

Thử ngay: mở chat mới, gõ *“Làm bài Facebook về tiết kiệm tiền điện cho nhà phố 4 tầng”*. Claude sẽ hỏi brief rồi đề xuất mã khuôn (ví dụ T1, S3).

> Khi bộ nhận diện cập nhật (thông báo trong nhóm), tải lại zip, xoá skill cũ (**… → Delete**) rồi upload bản mới.

## Bước 2 – Tạo Project “SolarOn Marketing” nối với GitHub (10 phút)

Project giúp Claude đọc thẳng manual, khuôn và quy trình brief trong repo, luôn theo bản mới nhất.

1. claude.ai → **Projects → Create project**, đặt tên **SolarOn Marketing**.
2. Kết nối GitHub (một lần): **Customize → Connectors → GitHub Integration → Connect**, đăng nhập tài khoản GitHub đã được mời vào repo.
3. Trong Project, mục **Project knowledge** → bấm **+** → **GitHub** → dán link `https://github.com/yenlelhy-del/solaronbranddesign` → chọn các mục:
   - `HUONG_DAN_MARKETING.md`
   - `guideline/SolarOn_Brand_Guideline_Manual_2027.md`
   - `skills/solaron-brand-design/references/` (cả thư mục)
   - `templates/visual/README.md`, `templates/BRIEF_MAU.md`
   - `tokens/`
4. Mục **Instructions** của Project, dán đoạn sau:

```
Em là trợ lý content/thiết kế cho thương hiệu SolarOn. Luôn làm theo skill solaron-brand-design và các file trong Project knowledge.
- Nhận brief: thiếu thông tin thì hỏi một lượt, tối đa 5 câu, có lựa chọn sẵn; đủ thì đề xuất ngay 2–3 mã khuôn kèm lý do.
- Logo chữ thường "solaron" lấy từ file gốc; trong câu viết "SolarOn". Chỉ font Be Vietnam Pro.
- Ghi "Hotline 056 395 9999", không ghi Zalo. Số tiết kiệm ghi "ước tính" + quy mô hệ; giá ghi "niêm yết, đã gồm VAT".
- Ảnh khách, câu nói, hoá đơn, số liệu khách phải thật và khách đã đồng ý.
- Không nhắc thương hiệu nào ngoài SolarOn, FoxESS, Growatt.
- Không hiển thị bất kỳ thông tin nào của EliteID (tên EliteID, tên pháp nhân, địa chỉ, MST, email @eliteid) trên nội dung SolarOn – chân trang, báo giá, tài liệu, chữ ký email chỉ ghi Hotline 056 395 9999 và solaron.vn.
- Yêu cầu trái luật thương hiệu: nói rõ luật nào và đưa cách làm đúng.
```

5. Khi chị Yến báo repo có cập nhật: mở Project → bấm biểu tượng **Sync** ở mục GitHub để lấy bản mới.

## Bước 3 – Claude Code / app Claude trên máy tính (tuỳ chọn, cho người dựng file)

Dùng khi cần Claude **dựng và xuất file** từ khuôn SVG, chạy `brand_lint.py`, hoặc gửi thay đổi lên repo.

1. Tải repo về máy: trên GitHub bấm **Code → Download ZIP** rồi giải nén, hoặc `git clone https://github.com/yenlelhy-del/solaronbranddesign`.
2. Cài 6 file font trong `fonts/1_Be_Vietnam_Pro/` vào máy.
3. Mở thư mục repo bằng Claude Code (hoặc thêm thư mục vào chat trong app Claude trên máy tính). Claude tự đọc `CLAUDE.md` và nạp skill trong `.claude/skills/`.
4. Muốn sửa luật hay thêm khuôn: nhờ Claude tạo nhánh mới và mở yêu cầu thay đổi (pull request) theo [`HUONG_DAN_GUI_THAY_DOI.md`](HUONG_DAN_GUI_THAY_DOI.md). Không đẩy thẳng lên `main` (đã khoá, chủ thương hiệu duyệt).

---

## Mẹo nhờ Claude cho nhanh

- Brief một câu là đủ để bắt đầu: *mục tiêu + kênh + thông điệp + có ảnh gì*. Ví dụ: “Story ưu đãi khảo sát miễn phí tháng 12, có ảnh kỹ thuật viên ở mái nhà”.
- Gọi thẳng mã khuôn khi đã biết: “Dựng E3 cho công trình chị Lan, hệ 8 kWp, pin 10 kWh, câu nói: …”.
- Nhờ soát bài trước khi đăng: dán nội dung hoặc ảnh và gõ “soát luật thương hiệu SolarOn”.
- Ảnh khách, hoá đơn, số điện thoại khách: **không** đưa lên repo (repo công khai), chỉ dùng trong chat của mình.

## Lỗi thường gặp

| Hiện tượng | Cách xử lý |
|---|---|
| Upload skill báo lỗi | Kiểm tra đã bật *Code execution and file creation*; upload đúng file zip, không giải nén |
| Claude không nhắc tới mã khuôn | Kiểm tra skill đã bật; làm việc trong Project “SolarOn Marketing” |
| Project không thấy repo | Tài khoản GitHub chưa được mời vào repo hoặc chưa kết nối GitHub trong Connectors |
| Claude dùng luật cũ | Bấm **Sync** trong Project; tải lại skill zip bản mới |
