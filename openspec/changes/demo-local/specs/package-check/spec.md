# Spec Delta

## Purpose

Tự kiểm cấu trúc gói và manifest sau khi tải lên, để chỉ gói đúng mẫu mới tới tay người duyệt.

## ADDED Requirements

### Requirement: Kiểm xong thì đổi trạng thái
Khi có gói mới, hệ thống MUST tự kiểm gói rồi chuyển phiên bản sang "Chờ duyệt" nếu đạt, hoặc "Không hợp lệ" kèm danh sách lỗi nếu không đạt (FR-5.1, FR-5.3).

#### Scenario: Gói hợp lệ
- **WHEN** worker kiểm một gói đúng mẫu
- **THEN** phiên bản sang "Chờ duyệt" và có danh sách quyền, domain và file lấy từ gói

### Requirement: Từ chối gói nguy hiểm
Hệ thống MUST đánh dấu "Không hợp lệ" với gói hỏng, gói quá 100.000.000 byte sau giải nén, gói quá 2.000 file, gói có đường dẫn trỏ ra ngoài, gói có liên kết tượng trưng, và gói có file nén bên trong (FR-5.2, một phần).

#### Scenario: Năm gói sai (AC-05.1)
- **WHEN** worker lần lượt kiểm gói zip hỏng, gói giải nén ra 101 MB, gói có 2.001 file, gói có file `../../a.js` và gói có một file `.zip` bên trong
- **THEN** cả năm sang "Không hợp lệ" với năm mã lỗi khác nhau và không file nào được ghi ra đĩa

### Requirement: Không chạy mã trong gói
Hệ thống MUST NOT chạy bất kỳ mã nào trong gói khi kiểm (FR-5.2, một phần).

#### Scenario: Gói mồi (AC-05.21, một phần)
- **WHEN** worker kiểm một gói có mã sẽ ghi ra một file nếu bị chạy
- **THEN** file đó không xuất hiện

### Requirement: Kiểm manifest
Hệ thống MUST kiểm `manifest.json` ở thư mục gốc theo schema chung, gồm `id`, `name`, `version`, `entry`, `minHostVersion`, `permissions` và `domains`. Sai trường nào thì lỗi ghi tên trường đó (FR-5.3).

#### Scenario: Thiếu entry (AC-05.2)
- **WHEN** manifest không có trường `entry`
- **THEN** phiên bản "Không hợp lệ" và lỗi ghi `entry`

#### Scenario: Entry trỏ tới file không có
- **WHEN** manifest khai `entry` là `index.html` nhưng gói không có file này
- **THEN** phiên bản "Không hợp lệ" và lỗi ghi `entry`

#### Scenario: Quyền lạ
- **WHEN** manifest khai quyền `contacts`
- **THEN** phiên bản "Không hợp lệ" và lỗi ghi `contacts`

### Requirement: Manifest khớp thông tin đã nhập
Nếu mã, tên mini-app hoặc số phiên bản trong manifest khác với CMS, hệ thống MUST đánh dấu "Không hợp lệ" và ghi cả hai giá trị (FR-5.8).

#### Scenario: Lệch số phiên bản (AC-05.3)
- **WHEN** người nộp nhập 1.2.0 còn manifest ghi 1.1.9
- **THEN** phiên bản "Không hợp lệ" và lỗi có cả 1.2.0 lẫn 1.1.9

### Requirement: Mỗi quyền phải có lý do
Nếu manifest khai một quyền mà thiếu lý do, hệ thống MUST đánh dấu "Không hợp lệ" và ghi tên quyền (FR-5.12).

#### Scenario: Camera không có lý do (AC-05.4)
- **WHEN** manifest khai `camera` mà không có lý do
- **THEN** phiên bản "Không hợp lệ" và lỗi ghi `camera`

### Requirement: Chỉ nhận loại file cho phép
Hệ thống MUST đánh dấu "Không hợp lệ" khi gói có file với đuôi ngoài danh sách file chữ, ảnh, font, âm thanh và video. Demo xét theo đuôi, chưa xét theo nội dung (FR-5.14, một phần).

#### Scenario: Gói có file chương trình
- **WHEN** gói có file `tool.exe`
- **THEN** phiên bản "Không hợp lệ" và lỗi ghi `tool.exe`

### Requirement: Phân biệt lỗi hệ thống với lỗi của gói
Nếu việc kiểm hỏng vì hệ thống, hệ thống MUST chuyển phiên bản sang "Kiểm tra lỗi" và ghi nội dung lỗi, không đánh dấu gói là không hợp lệ (FR-5.10, một phần).

#### Scenario: Không đọc được kho gói
- **WHEN** worker không đọc được gói từ kho
- **THEN** phiên bản ở "Kiểm tra lỗi", lịch sử ghi nguyên nhân và worker vẫn xử lý việc kế tiếp
