# Hướng dẫn cho AI agent trong repo này

Repo là nguồn chuẩn nhận diện thương hiệu SolarOn. Mọi việc thiết kế, viết nội dung, dựng trang cho SolarOn:

1. Dùng skill `skills/solaron-brand-design/SKILL.md` (Claude Code tự nạp qua `.claude/skills/`). Đọc đúng file `references/` cho loại ấn phẩm.
2. Lấy logo, icon, vòng nút nguồn từ `logo/` hoặc `skills/solaron-brand-design/assets/` – không vẽ lại, không gõ logo bằng font.
3. Màu, font, cỡ chữ lấy từ `tokens/`.
4. Chạy `scripts/brand_lint.py` và soi ảnh xuất ra ở cỡ thật (dấu tiếng Việt) trước khi bàn giao.

Không sửa `guideline/*.pdf` và `logo/` trừ khi chủ thương hiệu yêu cầu; thay đổi quy tắc phải cập nhật cả manual (`.md`, `.txt`, `.pdf`), `tokens/` và `SKILL.md` cho khớp.
Không nhắc tới bất kỳ thương hiệu/đơn vị nào khác ngoài SolarOn, FoxESS, Growatt. Không hiển thị bất kỳ thông tin nào của EliteID (tên EliteID, tên pháp nhân, địa chỉ, MST, email @eliteid) trên nội dung SolarOn – chân trang, báo giá, tài liệu, chữ ký email chỉ ghi Hotline 056 395 9999 và solaron.vn.
