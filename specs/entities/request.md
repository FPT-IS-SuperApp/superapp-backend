# Entity: request

Đơn hoàn ứng và đơn nghỉ phép. UC-16, UC-17, UC-18, UC-19.

Máy chủ lưu đơn là backend riêng với database riêng, chỉ nhận token danh tính của mini-app (QD-78). Nó không phải một module trong `app/`.

**Câu hỏi mở (CH-08):** chưa ai chốt máy chủ này nằm ở repo nào. QD-64 và QD-78 không nói. Chốt câu này trước khi viết change đầu tiên cho UC-16. `repos` ở bốn UC trên ghi tạm `[backend, web]`.

## Dữ liệu cần lưu

Chép từ SRS v0.3 mục 6.4. Bản tạm, phần B viết lại kèm mục đích, người xem, thời hạn giữ và cách xoá.

| Đối tượng | Thông tin chính | Quy tắc |
|---|---|---|
| Đơn | Loại đơn, mã gửi, người gửi, phòng lúc gửi, số tiền, ngày hoá đơn, ảnh và mã băm ảnh, hoặc ngày nghỉ, lý do, trạng thái | Ảnh hoá đơn chỉ người gửi, người có quyền duyệt đơn đó và kế toán xem được. |
| Lịch sử xử lý đơn | Đơn, người xử lý, trạng thái mới, lý do, thời điểm | Chỉ thêm, không sửa. |

## Aggregate và value object

*Đề xuất, chưa duyệt. SRS không có phần này.*

- Aggregate `Request`: loại đơn, người gửi, phòng lúc gửi, trạng thái, lịch sử xử lý. Hai loại là `ExpenseRequest` và `LeaveRequest`.
- Value object: `SubmissionId` (FR-9.8), `Money` (FR-9.11, FR-9.21), `InvoiceImage` (mã băm, loại, dung lượng), `DateRange`.

## Trạng thái

- Đơn hoàn ứng: FR-9.2 liệt kê năm trạng thái.
- Đơn nghỉ phép: FR-9.7 liệt kê bốn trạng thái.

## Luật bất biến

- Không ai xử lý đơn của mình: FR-9.6.
- Một mã gửi chỉ có một đơn: FR-9.8.
- Đơn đã đổi trạng thái thì thao tác tới sau bị từ chối: FR-9.9.
- Người duyệt theo phòng lúc gửi: FR-9.10.
- Không hỏi được nền tảng thì từ chối, không đoán: FR-9.19.

> [MÂU THUẪN: MT-2. SRS lưu ảnh hoá đơn trên Cloudflare R2. QD-98 (đề xuất) giữ ảnh trên máy chủ lưu đơn, không đưa lên dịch vụ nước ngoài.]
