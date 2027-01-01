# Spec Delta

## Purpose

Lưu lựa chọn đồng ý hoặc từ chối của người dùng cho từng quyền của từng mini-app, làm bằng chứng và để app không hỏi lại.

## ADDED Requirements

### Requirement: Lưu lựa chọn quyền
Khi người dùng đồng ý hoặc từ chối một quyền, hệ thống MUST lưu người dùng, mini-app, quyền, lý do đã hiện, phiên bản, lựa chọn và thời điểm. Lý do lấy từ manifest của phiên bản đó, mỗi lần chọn là một dòng mới (FR-2.11).

#### Scenario: Đủ bảy trường (AC-03.9)
- **WHEN** An đồng ý quyền `user.profile` cho một mini-app
- **THEN** bản ghi trên máy chủ có đủ bảy trường trên

#### Scenario: Đổi lựa chọn
- **WHEN** An đã từ chối rồi đồng ý khi được hỏi lại
- **THEN** máy chủ có hai dòng và trả lựa chọn mới nhất cho app

### Requirement: Chỉ nhận quyền đã khai
Hệ thống MUST từ chối lưu lựa chọn cho quyền không có trong manifest của phiên bản, hoặc khi người dùng không được mở phiên bản đó (FR-2.2, một phần).

#### Scenario: Quyền không khai
- **WHEN** app gửi lựa chọn `camera` cho phiên bản chỉ khai `user.profile`
- **THEN** hệ thống trả 422 và không lưu

### Requirement: Lựa chọn là của riêng từng người
Hệ thống MUST chỉ trả lựa chọn quyền cho chính người đã chọn, và lựa chọn ở mini-app này không áp dụng cho mini-app khác (FR-2.3, FR-2.11).

#### Scenario: Hai người cùng dùng một mini-app
- **WHEN** An đã đồng ý, rồi một người khác cùng nhóm xin mở mini-app đó
- **THEN** người kia nhận danh sách lựa chọn rỗng
