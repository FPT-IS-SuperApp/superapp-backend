# Spec Delta

## Purpose

Quản lý mini-app và các phiên bản của nó: đăng ký, nhận gói, trạng thái và lịch sử trạng thái.

## ADDED Requirements

### Requirement: Đăng ký mini-app
Thành viên đội phát triển MUST đăng ký được mini-app cho đội mình với đủ mã, tên, mô tả và biểu tượng. Biểu tượng là ảnh PNG hoặc JPEG không quá 100.000 byte (FR-3.2; giới hạn ảnh là giả định).

#### Scenario: Đăng ký hợp lệ
- **WHEN** Bình đăng ký mã `vn.fpt.demo.reimbursement` với đủ bốn thông tin
- **THEN** hệ thống tạo mini-app thuộc đội Alpha

#### Scenario: Thiếu biểu tượng
- **WHEN** Bình đăng ký mini-app mà không gửi biểu tượng
- **THEN** hệ thống trả 422 và không tạo mini-app

### Requirement: Luật đặt mã mini-app
Hệ thống MUST chỉ nhận mã gồm chữ thường, số và dấu chấm, bắt đầu bằng chữ, không có hai dấu chấm liền nhau, không kết thúc bằng dấu chấm, tối đa 63 ký tự và chưa ai dùng (FR-3.2).

#### Scenario: Sáu mã sai (AC-04.12)
- **WHEN** Bình lần lượt đăng ký `1vn.fpt`, `vn..fpt`, `vn.fpt.`, `vn-fpt`, `VN.fpt` và một mã dài 64 ký tự
- **THEN** cả sáu lần trả 422

#### Scenario: Mã đã có (AC-04.1)
- **WHEN** Bình đăng ký một mã đã tồn tại
- **THEN** hệ thống trả 409 với mã `code_taken`

### Requirement: Nhận gói không chờ kiểm
Khi thành viên đội sở hữu tải gói `.zip` kèm số phiên bản, hệ thống MUST lưu gói, tính mã băm, tạo phiên bản "Đang kiểm tra" và trả lời ngay mà không chờ kiểm xong (FR-3.3, FR-5.1).

#### Scenario: Worker đang dừng (AC-04.5)
- **WHEN** Bình tải một gói hợp lệ lúc worker đang dừng, rồi worker chạy lại
- **THEN** Bình nhận 202 ngay, phiên bản ở "Đang kiểm tra", và worker tự kiểm khi chạy lại

#### Scenario: Người ngoài đội tải gói (AC-04.2)
- **WHEN** một người có vai trò đội phát triển nhưng không thuộc đội sở hữu gọi thẳng API tải gói
- **THEN** hệ thống trả 403 và danh sách phiên bản không đổi

### Requirement: Giới hạn dung lượng gói
Hệ thống MUST từ chối ngay gói lớn hơn 20.000.000 byte (FR-5.2, một phần).

#### Scenario: Gói 21 MB (AC-04.6)
- **WHEN** Bình tải lên gói 21.000.000 byte
- **THEN** hệ thống trả 413 với mã `package_too_large` và danh sách phiên bản không đổi

### Requirement: Luật số phiên bản
Hệ thống MUST chỉ nhận số phiên bản dạng ba số, chưa từng dùng, và lớn hơn mọi bản từng được duyệt của mini-app, so theo từng số (FR-3.19).

#### Scenario: So theo từng số (AC-04.3)
- **WHEN** mini-app có 1.9.0 từng được duyệt và 9.9.9 không hợp lệ, và Bình lần lượt gửi 9.9.9, 1.8.0, `1.10` rồi 1.10.0
- **THEN** ba số đầu bị từ chối và 1.10.0 được nhận

### Requirement: Một phiên bản chờ cho mỗi mini-app
Trong lúc mini-app có phiên bản ở "Đang kiểm tra", "Kiểm tra lỗi" hoặc "Chờ duyệt", hệ thống MUST từ chối gói mới của mini-app đó (FR-3.12).

#### Scenario: Đang có bản chờ duyệt (AC-04.4, một phần)
- **WHEN** phiên bản 1.2.0 đang "Chờ duyệt" và Bình tải 1.3.0
- **THEN** hệ thống trả 409 với mã `version_pending` và nêu số 1.2.0

### Requirement: Kho gói lỗi thì không tạo phiên bản
Nếu kho gói không nhận được file, hệ thống MUST báo lỗi, không tạo phiên bản và không tính số đó là đã dùng (FR-3.26).

#### Scenario: Tải lại sau khi sửa kho gói (AC-04.11)
- **WHEN** kho gói hỏng lúc Bình tải 1.3.0, sau đó kho gói được sửa và Bình tải lại 1.3.0
- **THEN** lần đầu trả 503, lần hai được nhận

### Requirement: Xem phiên bản và lịch sử
Hệ thống MUST trả mọi phiên bản của mini-app cùng trạng thái, và lịch sử mỗi lần đổi trạng thái gồm trạng thái cũ, trạng thái mới, người làm, lý do và thời điểm (FR-3.4, một phần).

#### Scenario: Xem lịch sử một phiên bản đã thu hồi
- **WHEN** Dung mở phiên bản đã đi qua kiểm, duyệt, phát hành và thu hồi
- **THEN** lịch sử có đủ năm dòng theo đúng thứ tự, dòng cuối có lý do thu hồi

### Requirement: Phạm vi xem của từng vai trò
Hệ thống MUST cho quản trị viên và người duyệt xem mọi mini-app, và cho đội phát triển chỉ xem mini-app của đội mình (FR-7.6, một phần).

#### Scenario: Đội khác mở phiên bản
- **WHEN** một người có vai trò đội phát triển mở phiên bản của mini-app không thuộc đội mình
- **THEN** hệ thống trả 403
