# Entity: release

Phát hành, nhóm người dùng, phòng, sự đồng ý quyền. UC-02, UC-03, UC-07, UC-08, UC-12. Module này còn trả trạng thái cho app chủ, ký gói và cấp token danh tính.

## Dữ liệu cần lưu

Chép từ SRS v0.3 mục 6.4. Bản tạm, phần B viết lại kèm mục đích, người xem, thời hạn giữ và cách xoá.

| Đối tượng | Thông tin chính | Quy tắc |
|---|---|---|
| Nhóm người dùng | Tên, danh sách thành viên | Một người thuộc được nhiều nhóm. |
| Phòng | Tên, danh sách quản lý | Có một hoặc nhiều quản lý. |
| Bản phát hành | Phiên bản, nhóm, người phát hành, thời điểm, chữ ký | Mỗi mini-app có tối đa một bản đang phát hành. |
| Sự đồng ý | Người dùng, mini-app, quyền, lý do đã hiện, phiên bản, lựa chọn, thời điểm | Chỉ thêm. Không vai trò nào xem được của người khác. |
| Máy nhận thông báo | Người dùng, mã máy | Xoá khi đăng xuất (FR-2.25). |

## Aggregate và value object

*Đề xuất, chưa duyệt. SRS không có phần này.*

- Aggregate `Release`: một phiên bản, tập nhóm được cấp, chữ ký, người phát hành.
- Aggregate `UserGroup`: tên, thành viên.
- Aggregate `Department`: tên, quản lý. Máy chủ lưu đơn hỏi dữ liệu này qua API (QD-78).
- Aggregate `Consent`: theo người dùng, mini-app và quyền. Mỗi lựa chọn là một dòng mới.
- Entity `PushDevice`: máy nhận thông báo của một người.
- Value object: `Signature`, `ConsentChoice`, `PermissionReason`, `RunStatus` (kết luận của một lần hỏi trạng thái).

## Luật bất biến

- Chỉ phát hành bản đã duyệt, cho ít nhất một nhóm: FR-3.5. Có báo cáo quét tĩnh đầy đủ: FR-3.28.
- Ký không được thì không đổi trạng thái nào: FR-3.24.
- Thứ tự xét khi app hỏi trạng thái: QD-45.
- Không xoá nhóm đang được cấp: FR-3.18.
- Không vai trò nào xem được lựa chọn quyền của người khác: QD-88.

> [MÂU THUẪN: MT-3. SRS gửi thông báo từ máy chủ qua Firebase. QD-19 chỉ cho hiện thông báo trên máy. SRS mục 6.7 nói nhóm đã đổi QD-19, sổ chưa ghi.]
