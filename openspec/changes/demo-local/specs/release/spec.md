# Spec Delta

## Purpose

Đưa phiên bản đã duyệt tới đúng nhóm người dùng, cấm phiên bản bị thu hồi, và trả cho app thông tin cần để mở mini-app.

## ADDED Requirements

### Requirement: Phát hành cho nhóm
Quản trị viên MUST phát hành được phiên bản "Đã duyệt" cho một hoặc nhiều nhóm. Phiên bản ở trạng thái khác, hoặc không chọn nhóm nào, thì hệ thống từ chối (FR-3.5).

#### Scenario: Phát hành bản đã duyệt
- **WHEN** Dung phát hành một phiên bản "Đã duyệt" cho nhóm Kinh doanh
- **THEN** phiên bản sang "Đang phát hành" và lưu nhóm, người làm, thời điểm

#### Scenario: Phiên bản chưa duyệt (AC-07.1)
- **WHEN** Dung gọi API phát hành một phiên bản "Chờ duyệt"
- **THEN** hệ thống trả 409 với mã `state_changed` và trạng thái không đổi

#### Scenario: Không chọn nhóm
- **WHEN** Dung phát hành với danh sách nhóm rỗng
- **THEN** hệ thống trả 422

### Requirement: Một bản đang phát hành
Khi phát hành một phiên bản, hệ thống MUST chuyển bản đang phát hành của cùng mini-app về "Đã duyệt" trong cùng một thao tác (FR-3.20).

#### Scenario: Thay bản cũ (AC-07.2)
- **WHEN** 1.0.0 đang phát hành và Dung phát hành 1.1.0
- **THEN** 1.1.0 ở "Đang phát hành" và 1.0.0 ở "Đã duyệt"

### Requirement: Thu hồi phiên bản
Quản trị viên MUST thu hồi được phiên bản "Đang phát hành" hoặc "Đã duyệt", kèm lý do ít nhất 10 ký tự không tính khoảng trắng (FR-3.6).

#### Scenario: Thu hồi bản đang phát hành (AC-08.1, một phần)
- **WHEN** Dung thu hồi phiên bản đang phát hành với lý do "Lộ API key của đối tác"
- **THEN** phiên bản ở "Đã thu hồi", CMS có lý do, và mini-app không còn trong danh sách của An

#### Scenario: Thu hồi không có lý do (AC-08.5, một phần)
- **WHEN** Dung thu hồi với lý do trống
- **THEN** hệ thống trả 422 và phiên bản vẫn đang phát hành

### Requirement: Thu hồi là vĩnh viễn
Hệ thống MUST từ chối mọi yêu cầu đổi trạng thái của phiên bản "Đã thu hồi" (FR-3.10).

#### Scenario: Phát hành lại bản đã thu hồi (AC-08.2)
- **WHEN** Dung phát hành một phiên bản đã thu hồi
- **THEN** hệ thống trả 409 với mã `state_changed`

### Requirement: App chỉ thấy mini-app của nhóm mình
Hệ thống MUST chỉ trả cho app các mini-app đang phát hành cho ít nhất một nhóm của người dùng, với tên và biểu tượng lưu trong CMS (FR-1.3, FR-1.21).

#### Scenario: Trong và ngoài nhóm (AC-01.2)
- **WHEN** mini-app phát hành cho nhóm Kinh doanh, rồi An và Bình cùng xem danh sách
- **THEN** An thấy mini-app, Bình không thấy

### Requirement: Thông tin để mở mini-app
Khi app xin mở một mini-app, hệ thống MUST trả phiên bản đang phát hành, mã băm SHA-256, file mở đầu, quyền kèm lý do, domain, phiên bản app tối thiểu và lựa chọn quyền mới nhất của chính người đó (FR-1.4, một phần: chưa có chữ ký; FR-1.16).

#### Scenario: Người trong nhóm
- **WHEN** An xin mở mini-app đang phát hành cho nhóm Kinh doanh
- **THEN** hệ thống trả đủ các thông tin trên

### Requirement: Lý do không mở được
Khi không cho mở, hệ thống MUST trả mã lỗi riêng cho hai trường hợp: người dùng không thuộc nhóm được cấp, và phiên bản phát hành gần nhất đã bị thu hồi. Không trả lý do thu hồi cho app (FR-1.7, FR-1.8, FR-3.6).

#### Scenario: Bấm từ danh sách cũ sau khi thu hồi (AC-02.13, một phần)
- **WHEN** phiên bản vừa bị thu hồi và An xin mở mini-app
- **THEN** hệ thống trả 410 với mã `revoked` và không có lý do thu hồi

#### Scenario: Người ngoài nhóm
- **WHEN** Bình không thuộc nhóm được cấp và xin mở mini-app
- **THEN** hệ thống trả 403 với mã `no_access`

### Requirement: Kiểm quyền khi tải gói
Hệ thống MUST chỉ cho tải gói của phiên bản đang phát hành, và chỉ cho người thuộc nhóm được cấp (FR-3.7, một phần).

#### Scenario: Người ngoài nhóm gọi thẳng API tải gói (AC-07.4, một phần)
- **WHEN** Bình không thuộc nhóm được cấp và gọi API tải gói
- **THEN** hệ thống trả 403 và không gửi nội dung gói

#### Scenario: Tải gói đã thu hồi
- **WHEN** An gọi API tải gói của phiên bản đã thu hồi
- **THEN** hệ thống trả 410 với mã `revoked`
