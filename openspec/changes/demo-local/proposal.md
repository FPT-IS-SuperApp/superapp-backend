# Demo chạy local: phần backend

## Why

Nhóm cần một bản demo chạy thật trên máy local cho buổi họp thứ Tư 06/01/2027. Backend hiện mới có khung FastAPI, worker và Postgres, chưa có nghiệp vụ nào. Change này thêm đủ API để một gói `.zip` đi hết luồng: tải lên, kiểm, duyệt, phát hành, mở trên app, thu hồi.

## What Changes

- Thêm đăng nhập tạm bằng bốn tài khoản mẫu, chỉ bật ở chế độ demo.
- Thêm đăng ký mini-app, tải gói và xem phiên bản.
- Worker kiểm gói và manifest, rồi chuyển phiên bản sang "Chờ duyệt" hoặc "Không hợp lệ".
- Thêm duyệt, từ chối, phát hành cho nhóm và thu hồi.
- Thêm API cho app: danh sách mini-app, thông tin để mở, tải gói, lưu lựa chọn quyền.
- Thêm kho gói là một thư mục trên máy, nằm sau interface để đổi sang R2.

## Giả định chờ Phúc chốt

Phúc đã yêu cầu viết spec trước khi viết code. Các điểm dưới đây là đề xuất, chưa phải quyết định.

| Mã | Giả định | Lệch so với tài liệu |
| --- | --- | --- |
| GD-1 | Demo chỉ gồm luồng năm bước: tải gói, duyệt và phát hành, mở trên app, hỏi quyền, thu hồi. | Chưa đủ đợt 1 |
| GD-2 | Đăng nhập bằng cách chọn tài khoản mẫu, không có mật khẩu, chưa có Keycloak. | FR-1.1, ADR-7 |
| GD-3 | Gói lưu ở thư mục trên máy. Có khoá R2 thì chuyển. | QD-63 |
| GD-4 | App chạy trên điện thoại Android thật cắm USB, máy ảo để dự phòng. | Không |
| GD-5 | Code demo được dùng tiếp, nên theo kiến trúc đã chốt. | Không |
| GD-6 | Code nghiệp vụ mới chia thư mục theo module `catalog`, `review`, `release`. | Theo QD-65, chờ câu 5 vòng 2 |
| GD-7 | Pipeline kiểm cấu trúc gói (một phần của S30, S31, S32) có ngay trong demo. | Kéo sớm từ đợt 2, chờ câu 2 vòng 2 |

## Không làm trong change này

- AI, quét tĩnh, báo cáo rủi ro và xem mã nguồn trong gói (FR-5.4 đến FR-5.7, FR-6, FR-7.2).
- Ký gói (FR-3.24, SEC-3). App chỉ so mã băm, nên chưa chống được máy chủ giả.
- Container `scanner` tách riêng (QD-61). Worker tự đọc gói và không chạy mã trong gói. Vì vậy chỉ dùng demo với gói do nhóm tự làm.
- Gỡ phát hành, quay lại bản cũ, rút gói, đổi nhóm của bản đang phát hành.
- Màn hình quản lý nhóm, đội và vai trò. Dữ liệu này nạp sẵn.
- Nhật ký thao tác riêng. Demo chỉ lưu lịch sử trạng thái và quyết định duyệt.
- Máy chủ lưu đơn, thông báo, thống kê, HTTPS.

## Capabilities

### New Capabilities

- `auth`: đăng nhập tạm, phiên và kiểm vai trò.
- `catalog`: đăng ký mini-app, nhận gói, danh sách phiên bản và lịch sử trạng thái.
- `package-check`: kiểm gói và manifest ở worker.
- `review`: danh sách chờ duyệt, phê duyệt và từ chối.
- `release`: phát hành, thu hồi, và API cho app lấy mini-app.
- `consent`: lưu lựa chọn quyền của người dùng.

### Modified Capabilities

Không có.

## Impact

- `openapi/openapi.yaml`: thêm các endpoint trong `design.md`. Đây là hợp đồng mà `superapp-web` và `superapp-mobile` dùng.
- Thêm bảng và migration mới, không sửa migration cũ.
- Thêm biến môi trường `DEMO_MODE` và `PACKAGE_DIR`.
- `compose.yaml`: API và worker dùng chung một volume chứa gói.
