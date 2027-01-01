# Entity: review

Báo cáo kiểm tra, phát hiện và quyết định duyệt. UC-05, UC-06, UC-10. Mã loại và mức độ của phát hiện nằm ở [finding-codes.md](../finding-codes.md).

## Dữ liệu cần lưu

Chép từ SRS v0.3 mục 6.4. Bản tạm, phần B viết lại kèm mục đích, người xem, thời hạn giữ và cách xoá.

| Đối tượng | Thông tin chính | Quy tắc |
|---|---|---|
| Báo cáo | Phiên bản, thời điểm, model, phiên bản câu lệnh, file chưa kiểm được | Một phiên bản có thể có nhiều báo cáo. |
| Phát hiện | Mã loại, mức độ, file, dòng, đoạn trích, giải thích, gợi ý, nguồn | Thuộc về một báo cáo. |
| Lần đánh dấu | Phát hiện, người đánh dấu, dấu, lý do, thời điểm | Lần sau không ghi đè lần trước. |
| Quyết định duyệt | Người duyệt, quyết định, lý do, báo cáo đã xem, file đã xác nhận | Chỉ thêm, không sửa. |

## Aggregate và value object

*Đề xuất, chưa duyệt. SRS không có phần này.*

- Aggregate `ReviewReport`: thuộc một phiên bản, chứa các `Finding` và danh sách file chưa kiểm được. Ghi xong thì không sửa.
- Aggregate `Decision`: người duyệt, kết quả, lý do, báo cáo đã xem, file đã xác nhận.
- Entity `FindingMark`: một lần đánh dấu một phát hiện. Lần sau thêm dòng mới.
- Value object: `FindingCode`, `Severity`, `CodeLocation` (file, dòng), `Mark` (`false_positive`, `risk_accepted`, `confirmed_secret`), `Reason` (FR-7.3).

## Luật bất biến

- Người của đội sở hữu không thao tác duyệt được: FR-7.7.
- Phát hiện mức Cao phải được xử lý hết trước khi phê duyệt: FR-7.8.
- Đã có "bí mật thật" thì không phê duyệt, không kiểm lại: FR-7.9.
- Quyết định gắn với báo cáo mới nhất: FR-7.14.
- AI không sửa được kết quả quét tĩnh: FR-6.8. AI không phê duyệt: FR-6.5.
