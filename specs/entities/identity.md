# Entity: identity

Người dùng, vai trò và nhật ký thao tác. UC-01, UC-11, UC-14. Code đặt ở `app/shared/`, vì module nào cũng cần.

UC-11 thuộc context này nhưng sửa cả dữ liệu của nơi khác: đội phát triển thuộc [catalog](catalog.md), nhóm người dùng và phòng thuộc [release](release.md). `shared` không gọi module nào, nên phần đội viết ở `catalog`, phần nhóm và phòng viết ở `release`.

## Dữ liệu cần lưu

Chép từ SRS v0.3 mục 6.4. Bản tạm, phần B viết lại kèm mục đích, người xem, thời hạn giữ và cách xoá.

| Đối tượng | Thông tin chính | Quy tắc |
|---|---|---|
| Người dùng | Mã từ hệ thống đăng nhập, tên, vai trò, phòng | Không lưu mật khẩu trong cơ sở dữ liệu của nhóm. Mỗi người thuộc một phòng. |
| Nhật ký thao tác | Người làm, hành động, đối tượng, giá trị cũ và mới, thời điểm | Chỉ thêm, không sửa. |

## Aggregate và value object

*Đề xuất, chưa duyệt. SRS không có phần này.*

- Aggregate `User`: mã từ hệ thống đăng nhập, tên, tập vai trò.
- Value object `Role`: `user`, `developer`, `reviewer`, `admin`.
- `AuditLog` không phải aggregate. Mỗi dòng chỉ được thêm.

## Luật bất biến

- Không ai tự đổi vai trò của mình: FR-3.14.
- Đổi vai trò có hiệu lực ở lần gọi API kế tiếp: FR-3.22.
- Không còn quản trị viên nào thì cấp lại từ cấu hình máy chủ: FR-3.23.
- Nhật ký không sửa từ CMS: FR-3.8. Chỉ lưu mã người dùng, không chép tên: QD-29.
