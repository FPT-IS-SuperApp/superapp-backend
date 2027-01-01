# Spec Delta

## Purpose

Cho người duyệt ngoài đội sở hữu quyết định phiên bản nào được phép phát hành, và lưu lại quyết định đó.

## ADDED Requirements

### Requirement: Danh sách chờ duyệt
Hệ thống MUST trả cho người duyệt mọi phiên bản đang "Chờ duyệt", bản tải lên trước xếp trước (FR-7.1, một phần: chưa có số phát hiện).

#### Scenario: Chỉ có bản chờ duyệt
- **WHEN** có một phiên bản "Chờ duyệt" và một phiên bản "Không hợp lệ"
- **THEN** danh sách chỉ có phiên bản "Chờ duyệt"

### Requirement: Phê duyệt hoặc từ chối
Người duyệt MUST phê duyệt hoặc từ chối được phiên bản "Chờ duyệt". Từ chối phải có lý do ít nhất 10 ký tự, không tính khoảng trắng. Phê duyệt thì lý do không bắt buộc (FR-7.3, một phần).

#### Scenario: Phê duyệt không ghi lý do (AC-06.20, một phần)
- **WHEN** Chi phê duyệt một phiên bản "Chờ duyệt" mà không ghi lý do
- **THEN** phiên bản sang "Đã duyệt"

#### Scenario: Từ chối với lý do quá ngắn
- **WHEN** Chi từ chối với lý do `không đạt`
- **THEN** hệ thống trả 422 và phiên bản vẫn "Chờ duyệt"

### Requirement: Không duyệt gói của đội mình
Nếu người duyệt là người tải gói, hoặc thuộc đội sở hữu ở bất kỳ lúc nào từ khi gói được tải lên, hệ thống MUST từ chối quyết định của người đó (FR-7.5, FR-7.7).

#### Scenario: Người duyệt thuộc đội sở hữu (AC-06.1, một phần)
- **WHEN** một người duyệt thuộc đội sở hữu gọi thẳng API phê duyệt
- **THEN** hệ thống trả 403 với mã `own_team` và trạng thái không đổi

#### Scenario: Đã rời đội sau khi gói được tải lên
- **WHEN** người duyệt thuộc đội lúc gói được tải lên, sau đó rời đội rồi phê duyệt
- **THEN** hệ thống trả 403 với mã `own_team`

### Requirement: Quyết định sau bị từ chối
Nếu phiên bản không còn "Chờ duyệt" khi quyết định tới máy chủ, hệ thống MUST từ chối và yêu cầu tải lại (FR-3.17, một phần).

#### Scenario: Hai người duyệt cùng lúc (AC-06.10)
- **WHEN** người thứ nhất từ chối, rồi người thứ hai phê duyệt từ trang đã mở trước đó
- **THEN** quyết định thứ hai trả 409 với mã `state_changed` và phiên bản ở "Bị từ chối"

### Requirement: Lưu quyết định
Hệ thống MUST lưu người duyệt, thời điểm, quyết định và lý do, và không có API nào sửa được (FR-7.4, một phần: chưa có báo cáo).

#### Scenario: Đội phát triển xem lý do từ chối
- **WHEN** Chi từ chối một phiên bản kèm lý do, rồi Bình mở phiên bản đó
- **THEN** Bình thấy tên người duyệt, thời điểm và lý do
