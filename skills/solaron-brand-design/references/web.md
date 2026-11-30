## 10. Website và landing page

### 10.1 Trang chủ

![Trang chủ](../../../guideline/assets/16_trang_chu.png)

- **Đầu trang:** logo 150 px bên trái, tối đa 4 mục menu, nút “Hotline” nền Navy bên phải. Không dùng dòng mô tả ở đầu trang.
- **Hero:** nhãn Leaf, tiêu đề Be Vietnam Pro 800 cỡ 64–72 px, mô tả 20 px, một nút chính xanh và một nút viền Navy.
- **Ảnh:** người thật trong nhà thật, bo góc 24 px.
- **Dải số:** nền Cloud, thẻ trắng; Sun Gold chỉ nhấn một con số.
- **Dưới nút:** luôn ghi giá nào niêm yết, giá nào ước tính.
- **Favicon:** icon nút nguồn (bộ file 03_Icon/Favicon).

### 10.2 Landing page trên điện thoại

![Landing page](../../../guideline/assets/17_landing_page.png)

- **Một trang, một mục tiêu:** khách để lại số điện thoại để nhận ước tính.
- **Thứ tự:** hero → lý do tin (bảo hành, pin LFP, xếp hạng hãng) → con số → gói nên chọn → 4 bước → form.
- **Thanh dưới đáy màn hình luôn hiện:** Gọi hotline (Navy) và Nhận ước tính (xanh).
- **Form tối đa 3 trường.** Ô “đồng ý để SolarOn liên hệ” **không tick sẵn** (Luật Bảo vệ dữ liệu cá nhân 2025).
- **Điện thoại:** nút cao từ 48 px, chữ nội dung từ 16 px, tiêu đề 36–40 px.

### 10.3 Quy cách thành phần

| Thành phần | Quy định |
|---|---|
| Tiêu đề | Be Vietnam Pro 800. H1 64–72 px máy tính, 36–40 px điện thoại; H2 40 / 28 px |
| Nội dung | Be Vietnam Pro 400, 18–20 px máy tính, 16 px điện thoại, dãn dòng 1,5 |
| Nút chính | Nền Tropical Green, chữ Navy Be Vietnam Pro 700, cao 48–56 px, bo tròn |
| Nút phụ | Viền Navy 2 px; nút tối nền Navy chữ trắng (Hotline) |
| Lưới | Rộng tối đa 1440 px; lề 80 px máy tính, 20 px điện thoại |
| Nền khối | Trắng và Cloud xen kẽ; Navy cho khối nhấn; tối đa một khối Sun Gold mỗi trang |
| Zalo OA | Avatar icon nút nguồn; ảnh bìa nền Navy, logo bản nền tối |

**Không được:** chữ trắng trên nút xanh (2,2 : 1); chữ Tropical Green trên nền trắng (dùng Leaf); hai nút chính trong một khối; form tick sẵn; ghi “Zalo” cạnh số hotline.

## Triển khai trên solaron.vn (tham chiếu: `/web/brand2027_reference.py`)

- Header: `/assets/brand/solaron_Logo_Primary_web.svg` (rộng ~150 px); footer nền Navy: `..._Reverse_web.svg`. Không dòng mô tả ở header.
- Favicon: `favicon.ico`, `favicon.svg` (icon nút nguồn trên Navy), `apple-touch-icon.png`; `theme-color #071B49`.
- Toàn trang chỉ nạp **Be Vietnam Pro** (400, 600, 700, 800): `h1, h2` 800, `h3` và nút 700, nhãn 600, nội dung 400. Không nạp Bricolage hay font nào khác.
- Màu xanh dạng chữ trên nền sáng (eyebrow, tag, số thứ tự, link) = **Leaf #007543**; trên hero Navy giữ Tropical Green.
- `.btn.primary`: nền #00CB6E, **chữ Navy**. Nút Hotline: nền Navy, chữ trắng. Hero: nền phẳng (Navy hoặc ảnh), **không gradient**.
- Tên thương hiệu trong `<title>`, alt, schema `name`: **SolarOn**. Giữ nguyên tên file cũ chỉ để không gãy đường dẫn.
- Form: tối đa 3 trường, ô đồng ý **không tick sẵn**; thanh đáy mobile: Gọi hotline (Navy) + Nhận ước tính (xanh).
