# Spec Delta

## Purpose

Cho phép đăng nhập tạm bằng tài khoản mẫu khi chạy demo, và kiểm vai trò ở máy chủ cho mọi thao tác.

## ADDED Requirements

### Requirement: Đăng nhập bằng tài khoản mẫu
Khi chế độ demo bật, hệ thống MUST trả danh sách tài khoản mẫu và cấp phiên có hạn 12 giờ cho tài khoản được chọn. Đây là cách đăng nhập tạm, thay cho hệ thống đăng nhập chung (FR-1.1, một phần).

#### Scenario: Chọn tài khoản mẫu
- **WHEN** người dùng đăng nhập với `username` là `an`
- **THEN** hệ thống trả token, thời điểm hết hạn và thông tin của An gồm vai trò và nhóm

#### Scenario: Tài khoản không có trong danh sách
- **WHEN** người dùng đăng nhập với `username` là `khong-co`
- **THEN** hệ thống trả 404 với mã `not_found` và không cấp token

### Requirement: Chế độ demo tắt mặc định
Hệ thống MUST tắt đăng nhập bằng tài khoản mẫu khi cấu hình không bật chế độ demo một cách rõ ràng (FR-1.1, một phần).

#### Scenario: Không đặt cấu hình demo
- **WHEN** API khởi động mà không có `DEMO_MODE`, rồi có người gọi hai endpoint đăng nhập mẫu
- **THEN** cả hai trả 404 và không cấp token

### Requirement: Đăng xuất huỷ phiên trên máy chủ
Khi người dùng đăng xuất, hệ thống MUST huỷ phiên đó ngay trên máy chủ (FR-1.2).

#### Scenario: Dùng lại token sau khi đăng xuất
- **WHEN** An đăng xuất rồi gọi API bằng token cũ
- **THEN** hệ thống trả 401 với mã `unauthenticated`

### Requirement: Kiểm vai trò ở máy chủ
Hệ thống MUST phân biệt bốn vai trò quản trị viên, người duyệt, đội phát triển và người dùng, và kiểm vai trò ở máy chủ cho mọi lời gọi (FR-3.1).

#### Scenario: Người dùng gọi thẳng API của CMS (AC-01.4)
- **WHEN** An chỉ có vai trò người dùng và gọi API danh sách chờ duyệt
- **THEN** hệ thống trả 403 với mã `forbidden`

#### Scenario: Gọi API không có phiên
- **WHEN** một lời gọi tới API danh sách mini-app không có token
- **THEN** hệ thống trả 401 với mã `unauthenticated`
