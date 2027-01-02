# Entity: usage

Lượt mở và lỗi của mini-app. UC-09. Module này không có lớp `domain`, vì chỉ ghi sự kiện và đếm (QD-65).

## Dữ liệu cần lưu

Chép từ SRS v0.3 mục 6.4. Bản tạm, phần B viết lại kèm mục đích, người xem, thời hạn giữ và cách xoá.

| Đối tượng | Thông tin chính | Quy tắc |
|---|---|---|
| Lượt mở và lỗi | Mini-app, phiên bản, thời điểm, mã sự kiện, loại và nội dung lỗi | Không lưu người mở. Giữ 90 ngày. |

## Aggregate và value object

*Đề xuất, chưa duyệt. SRS không có phần này.*

Không có aggregate. Mỗi sự kiện là một dòng dữ liệu, có mã sự kiện do app chủ tạo để gửi lại không bị đếm hai lần.

## Luật bất biến

- Không lưu người mở: FR-4.5.
- Gửi lại cùng mã sự kiện chỉ tính một lần: QD-54.
- Giữ 90 ngày: QD-29.
