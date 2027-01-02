# Entity: <context>

<Context này giữ những danh từ nào, một câu. UC-00. Dữ liệu chỉ đổi qua `app/<context>/public.py`.>

## Ngôn ngữ chung

Chỉ ghi từ có nghĩa riêng trong context này. Từ dùng chung nằm ở [glossary.md](../glossary.md), không chép lại.

| Từ | Nghĩa ở đây | Không nhầm với |
|---|---|---|

## Phạm vi và quan hệ

- **Gồm:** ...
- **Không gồm:** ..., vì thuộc context `...`.
- **Gọi tới:** context nào, để lấy gì.
- **Được gọi bởi:** context nào, để lấy gì.

## Dữ liệu cần lưu

| Đối tượng | Thông tin chính | Quy tắc |
|---|---|---|

Dữ liệu cá nhân thì ghi thêm: mục đích, ai xem được, giữ bao lâu, xoá thế nào.

## Vòng đời

Chỉ viết khi có trạng thái. Vẽ sơ đồ trạng thái theo [mẫu](../diagrams/_template.md), rồi lập bảng. Mã chuyển trạng thái lấy số CT kế tiếp, không dùng lại số cũ.

| Mã | Từ → tới | Ai làm | Điều kiện | Lưu thêm | Yêu cầu |
|---|---|---|---|---|---|
| CT-00 | ... → ... | ... | ... | ... | FR-0.1 |

## Aggregate và value object

- Aggregate `TenTiengAnh`: gồm gì, giữ luật nào phải đúng trong một giao dịch.
- Entity `TenTiengAnh`: có mã riêng, sống trong aggregate nào.
- Value object: `TenTiengAnh` (so bằng giá trị, không có mã riêng).

## Luật bất biến

Luật luôn đúng, bất kể ai gọi. Có FR thì dẫn mã, không chép lại câu.

- ...: FR-0.1.

## Câu hỏi mở

- CH-00: ..., chặn phần nào.
