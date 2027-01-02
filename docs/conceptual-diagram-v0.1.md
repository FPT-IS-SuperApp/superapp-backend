# Conceptual diagram v0.1

Sơ đồ dữ liệu của nền tảng Super App và ba mini-app, xếp theo luồng người dùng: bảy bước tách riêng, ba hình gộp, rồi một hình tổng. Mức chi tiết là level 2 (logical): có bảng, cột, khoá và quan hệ, chưa có kiểu cột, index của PostgreSQL.

**Trạng thái: đề xuất, chưa duyệt.** Lấy từ [data-model.md](../specs/diagrams/data-model.md), các file trong [entities](../specs/entities/) và 16 use case. UC-10 không có bảng, vì nhóm dự án tự chạy phép đo và spec không liệt kê dữ liệu cần lưu. Chỗ nào khác `specs/` thì `specs/` đúng cho tới khi bản này được duyệt.

## Quy ước

- Khoá chính tên `<bảng>_id`, kiểu `uuid`. Cột trỏ sang bảng khác mang đúng tên khoá chính của bảng đó.
- Cột trỏ tới `app_user` theo vai trò thì giữ tên vai trò: `sender_id`, `actor_id`, `recipient_id`, `reviewer_id`, `uploaded_by`, `marked_by`, `released_by`.
- Nét đứt: hai bảng thuộc hai module hoặc hai database, chỉ lưu mã, không đặt khoá ngoại.
- Bảng chỉ hiện khoá chính trong một bước là bảng đã vẽ đủ cột ở bước khác.

## Từng bước

### Bước 1. Đăng nhập và tổ chức (UC-01, UC-11, UC-14)

```mermaid
erDiagram
  app_user {
    uuid app_user_id PK
    uuid department_id
    string subject UK
    string display_name
    json roles
    boolean is_active
  }
  department {
    uuid department_id PK
    string name
  }
  department_manager {
    uuid department_manager_id PK
    uuid department_id FK
    uuid app_user_id
  }
  user_group {
    uuid user_group_id PK
    string name
  }
  user_group_membership {
    uuid user_group_membership_id PK
    uuid user_group_id FK
    uuid app_user_id
  }
  audit_log {
    uuid audit_log_id PK
    uuid actor_id FK
    string action
    string target
    json old_value
    json new_value
    datetime created_at
  }
  department |o..o{ app_user : "includes"
  app_user |o--o{ audit_log : "performs"
  department ||--o{ department_manager : "managed by"
  app_user ||..o{ department_manager : "manages"
  user_group ||--o{ user_group_membership : "has"
  app_user ||..o{ user_group_membership : "joins"
```

Người dùng, phòng, nhóm và nhật ký. Hai nhóm "quản lý cấp trên" và "kế toán" là hai dòng của `user_group`.

### Bước 2. Đăng ký và nộp gói (UC-04)

```mermaid
erDiagram
  app_user {
    uuid app_user_id PK
  }
  dev_team {
    uuid dev_team_id PK
    string name
  }
  team_membership {
    uuid team_membership_id PK
    uuid dev_team_id FK
    uuid app_user_id
    datetime joined_at
    datetime left_at
  }
  mini_app {
    uuid mini_app_id PK
    uuid dev_team_id FK
    string code UK
    string name
    string description
    string icon
    string push_secret_hash
  }
  mini_app_version {
    uuid mini_app_version_id PK
    uuid mini_app_id FK
    string version_number
    string entry
    string min_host_version
    string package_location
    string package_hash
    int package_size_bytes
    json permissions
    json domains
    string status
    uuid uploaded_by
    datetime uploaded_at
  }
  version_status_history {
    uuid version_status_history_id PK
    uuid mini_app_version_id FK
    string from_status
    string to_status
    uuid actor_id
    string reason
    json details
    datetime created_at
  }
  dev_team ||--o{ team_membership : "has"
  app_user ||..o{ team_membership : "joins"
  dev_team ||--o{ mini_app : "owns"
  mini_app ||--o{ mini_app_version : "has"
  app_user ||..o{ mini_app_version : "uploads"
  mini_app_version ||--|{ version_status_history : "records"
  app_user |o..o{ version_status_history : "changes"
```

Đội phát triển, mini-app và từng lần nộp gói. `left_at` giữ cả người đã rời đội để kiểm FR-7.7. `actor_id` trống nghĩa là hệ thống tự làm.

### Bước 3. Kiểm tra và duyệt gói (UC-05, UC-06)

```mermaid
erDiagram
  mini_app_version {
    uuid mini_app_version_id PK
  }
  app_user {
    uuid app_user_id PK
  }
  review_report {
    uuid review_report_id PK
    uuid mini_app_version_id
    string model
    string prompt_version
    json unchecked_files
    json largest_files
    datetime created_at
  }
  finding {
    uuid finding_id PK
    uuid review_report_id FK
    uuid copied_from_finding_id FK
    string code
    string severity
    string file
    int line
    string target
    string excerpt
    string explanation
    string suggestion
    string source
    boolean is_verified
  }
  finding_mark {
    uuid finding_mark_id PK
    uuid finding_id FK
    uuid marked_by
    string mark
    string reason
    datetime created_at
  }
  decision {
    uuid decision_id PK
    uuid mini_app_version_id
    uuid review_report_id FK
    uuid reviewer_id
    string outcome
    string reason
    json confirmed_files
    datetime created_at
  }
  mini_app_version ||..o{ review_report : "checked by"
  review_report ||--o{ finding : "contains"
  finding |o--o{ finding : "copied to"
  finding ||--o{ finding_mark : "marked by"
  app_user ||..o{ finding_mark : "marks"
  mini_app_version ||..o| decision : "decided by"
  review_report |o--o| decision : "basis of"
  app_user ||..o{ decision : "decides"
```

Kết quả kiểm gói và quyết định duyệt. `copied_from_finding_id` dùng cho phát hiện chép từ báo cáo trước (FR-7.14). `review_report_id` của `decision` trống khi bản được duyệt tay ở đợt 1.

### Bước 4. Phát hành và thu hồi (UC-07, UC-08)

```mermaid
erDiagram
  mini_app_version {
    uuid mini_app_version_id PK
  }
  app_user {
    uuid app_user_id PK
  }
  user_group {
    uuid user_group_id PK
  }
  release {
    uuid release_id PK
    uuid mini_app_version_id
    uuid released_by
    string signature
    string signing_key_code
    datetime released_at
  }
  release_user_group {
    uuid release_user_group_id PK
    uuid release_id FK
    uuid user_group_id FK
  }
  mini_app_version ||..o{ release : "released as"
  app_user ||..o{ release : "releases"
  release ||--|{ release_user_group : "granted to"
  user_group ||--o{ release_user_group : "receives"
```

Phát hành một phiên bản cho ít nhất một nhóm. Lý do gỡ và thu hồi nằm ở `version_status_history`.

### Bước 5. Mở app, cho quyền, thống kê (UC-02, UC-03, UC-09, UC-12)

```mermaid
erDiagram
  app_user {
    uuid app_user_id PK
  }
  mini_app_version {
    uuid mini_app_version_id PK
  }
  consent {
    uuid consent_id PK
    uuid app_user_id
    uuid mini_app_version_id
    string permission
    string reason_shown
    string choice
    datetime created_at
  }
  push_device {
    uuid push_device_id PK
    uuid app_user_id
    string device_token
  }
  usage_event {
    uuid usage_event_id PK
    uuid mini_app_version_id
    uuid event_id UK
    string kind
    string error_message
    datetime occurred_at
  }
  app_user ||..o{ consent : "chooses"
  mini_app_version ||..o{ consent : "asked in"
  app_user ||..o{ push_device : "uses"
  mini_app_version ||..o{ usage_event : "generates"
```

Lựa chọn quyền, máy nhận thông báo, lượt mở và lỗi. `usage_event` không lưu người mở (FR-4.5).

### Bước 6. Hoàn ứng và Nghỉ phép: gửi đơn (UC-16, UC-19)

```mermaid
erDiagram
  app_user {
    uuid app_user_id PK
  }
  department {
    uuid department_id PK
  }
  request_type {
    uuid request_type_id PK
    string code UK
    string name
  }
  request_attribute {
    uuid request_attribute_id PK
    uuid request_type_id FK
    string code
    string data_type
    boolean is_required
  }
  request {
    uuid request_id PK
    uuid request_type_id FK
    uuid submission_id UK
    uuid sender_id
    uuid department_id
    string reason
    string status
    datetime submitted_at
  }
  request_value {
    uuid request_value_id PK
    uuid request_id FK
    uuid request_attribute_id FK
    string value
  }
  request_type ||--o{ request_attribute : "defines"
  request_type ||--o{ request : "classifies"
  app_user ||..o{ request : "submits"
  department ||..o{ request : "department at submission"
  request ||--|{ request_value : "has"
  request_attribute ||--o{ request_value : "filled by"
```

Hoàn ứng và Nghỉ phép gửi đơn vào cùng một máy chủ. Thuộc tính riêng của từng loại đơn lưu theo EAV, xem bảng ở dưới.

Các dòng của `request_attribute`:

| request_type | code | data_type | is_required |
|---|---|---|---|
| expense | `amount` | integer | true |
| expense | `invoice_date` | date | true |
| expense | `invoice_image` | file | false |
| expense | `invoice_image_hash` | string | false |
| leave | `leave_from` | date | true |
| leave | `leave_to` | date | true |

### Bước 7. Duyệt đơn và xác nhận đã chi (UC-17, UC-18)

```mermaid
erDiagram
  request {
    uuid request_id PK
  }
  app_user {
    uuid app_user_id PK
  }
  request_history {
    uuid request_history_id PK
    uuid request_id FK
    uuid actor_id
    string new_status
    string reason
    datetime created_at
  }
  request_notification {
    uuid request_notification_id PK
    uuid request_id FK
    uuid request_history_id FK
    uuid recipient_id
    string kind
    string content
    datetime sent_at
  }
  request ||--|{ request_history : "records"
  app_user ||..o{ request_history : "handles"
  request ||--o{ request_notification : "triggers"
  request_history |o--o{ request_notification : "announced by"
  app_user ||..o{ request_notification : "receives"
```

Duyệt đơn và xác nhận đã chi. `request_history_id` trống khi thông báo là lời nhắc quá hạn (FR-9.15).

## Gộp dần

### Gộp A. Từ nộp gói tới quyết định duyệt

```mermaid
erDiagram
  app_user {
    uuid app_user_id PK
    uuid department_id
  }
  dev_team {
    uuid dev_team_id PK
  }
  team_membership {
    uuid team_membership_id PK
    uuid dev_team_id FK
    uuid app_user_id
  }
  mini_app {
    uuid mini_app_id PK
    uuid dev_team_id FK
  }
  mini_app_version {
    uuid mini_app_version_id PK
    uuid mini_app_id FK
    uuid uploaded_by
  }
  version_status_history {
    uuid version_status_history_id PK
    uuid mini_app_version_id FK
    uuid actor_id
  }
  review_report {
    uuid review_report_id PK
    uuid mini_app_version_id
  }
  finding {
    uuid finding_id PK
    uuid review_report_id FK
    uuid copied_from_finding_id FK
  }
  finding_mark {
    uuid finding_mark_id PK
    uuid finding_id FK
    uuid marked_by
  }
  decision {
    uuid decision_id PK
    uuid mini_app_version_id
    uuid review_report_id FK
    uuid reviewer_id
  }
  dev_team ||--o{ team_membership : "has"
  app_user ||..o{ team_membership : "joins"
  dev_team ||--o{ mini_app : "owns"
  mini_app ||--o{ mini_app_version : "has"
  app_user ||..o{ mini_app_version : "uploads"
  mini_app_version ||--|{ version_status_history : "records"
  app_user |o..o{ version_status_history : "changes"
  mini_app_version ||..o{ review_report : "checked by"
  review_report ||--o{ finding : "contains"
  finding |o--o{ finding : "copied to"
  finding ||--o{ finding_mark : "marked by"
  app_user ||..o{ finding_mark : "marks"
  mini_app_version ||..o| decision : "decided by"
  review_report |o--o| decision : "basis of"
  app_user ||..o{ decision : "decides"
```

Gộp bước 2 và 3. Chỉ hiện khoá.

### Gộp B. Từ phát hành tới sử dụng

```mermaid
erDiagram
  direction LR
  app_user {
    uuid app_user_id PK
    uuid department_id
  }
  audit_log {
    uuid audit_log_id PK
    uuid actor_id FK
  }
  department {
    uuid department_id PK
  }
  department_manager {
    uuid department_manager_id PK
    uuid department_id FK
    uuid app_user_id
  }
  user_group {
    uuid user_group_id PK
  }
  user_group_membership {
    uuid user_group_membership_id PK
    uuid user_group_id FK
    uuid app_user_id
  }
  mini_app_version {
    uuid mini_app_version_id PK
    uuid mini_app_id FK
    uuid uploaded_by
  }
  release {
    uuid release_id PK
    uuid mini_app_version_id
    uuid released_by
  }
  release_user_group {
    uuid release_user_group_id PK
    uuid release_id FK
    uuid user_group_id FK
  }
  consent {
    uuid consent_id PK
    uuid app_user_id
    uuid mini_app_version_id
  }
  push_device {
    uuid push_device_id PK
    uuid app_user_id
  }
  usage_event {
    uuid usage_event_id PK
    uuid mini_app_version_id
  }
  department |o..o{ app_user : "includes"
  app_user |o--o{ audit_log : "performs"
  department ||--o{ department_manager : "managed by"
  app_user ||..o{ department_manager : "manages"
  user_group ||--o{ user_group_membership : "has"
  app_user ||..o{ user_group_membership : "joins"
  app_user ||..o{ mini_app_version : "uploads"
  mini_app_version ||..o{ release : "released as"
  app_user ||..o{ release : "releases"
  release ||--|{ release_user_group : "granted to"
  user_group ||--o{ release_user_group : "receives"
  app_user ||..o{ consent : "chooses"
  mini_app_version ||..o{ consent : "asked in"
  app_user ||..o{ push_device : "uses"
  mini_app_version ||..o{ usage_event : "generates"
```

Gộp bước 1, 4 và 5. Chỉ hiện khoá.

### Gộp C. Ba mini-app trên một máy chủ lưu đơn

```mermaid
erDiagram
  direction LR
  app_user {
    uuid app_user_id PK
    uuid department_id
  }
  department {
    uuid department_id PK
  }
  department_manager {
    uuid department_manager_id PK
    uuid department_id FK
    uuid app_user_id
  }
  user_group {
    uuid user_group_id PK
  }
  user_group_membership {
    uuid user_group_membership_id PK
    uuid user_group_id FK
    uuid app_user_id
  }
  request_type {
    uuid request_type_id PK
  }
  request_attribute {
    uuid request_attribute_id PK
    uuid request_type_id FK
  }
  request {
    uuid request_id PK
    uuid request_type_id FK
    uuid sender_id
    uuid department_id
  }
  request_value {
    uuid request_value_id PK
    uuid request_id FK
    uuid request_attribute_id FK
  }
  request_history {
    uuid request_history_id PK
    uuid request_id FK
    uuid actor_id
  }
  request_notification {
    uuid request_notification_id PK
    uuid request_id FK
    uuid request_history_id FK
    uuid recipient_id
  }
  department |o..o{ app_user : "includes"
  department ||--o{ department_manager : "managed by"
  app_user ||..o{ department_manager : "manages"
  user_group ||--o{ user_group_membership : "has"
  app_user ||..o{ user_group_membership : "joins"
  request_type ||--o{ request_attribute : "defines"
  request_type ||--o{ request : "classifies"
  app_user ||..o{ request : "submits"
  department ||..o{ request : "department at submission"
  request ||--|{ request_value : "has"
  request_attribute ||--o{ request_value : "filled by"
  request ||--|{ request_history : "records"
  app_user ||..o{ request_history : "handles"
  request ||--o{ request_notification : "triggers"
  request_history |o--o{ request_notification : "announced by"
  app_user ||..o{ request_notification : "receives"
```

Gộp bước 6 và 7, thêm phòng và nhóm để biết ai được duyệt. Chỉ hiện khoá.

### Hình tổng

```mermaid
erDiagram
  direction LR
  app_user
  audit_log
  department
  department_manager
  user_group
  user_group_membership
  dev_team
  team_membership
  mini_app
  mini_app_version
  version_status_history
  review_report
  finding
  finding_mark
  decision
  release
  release_user_group
  consent
  push_device
  usage_event
  request_type
  request_attribute
  request
  request_value
  request_history
  request_notification
  department |o..o{ app_user : "includes"
  department ||--o{ department_manager : "managed by"
  app_user ||..o{ department_manager : "manages"
  user_group ||--o{ user_group_membership : "has"
  app_user ||..o{ user_group_membership : "joins"
  dev_team ||--o{ team_membership : "has"
  app_user ||..o{ team_membership : "joins"
  dev_team ||--o{ mini_app : "owns"
  mini_app ||--o{ mini_app_version : "has"
  mini_app_version ||--|{ version_status_history : "records"
  mini_app_version ||..o{ review_report : "checked by"
  review_report ||--o{ finding : "contains"
  finding |o--o{ finding : "copied to"
  finding ||--o{ finding_mark : "marked by"
  mini_app_version ||..o| decision : "decided by"
  review_report |o--o| decision : "basis of"
  mini_app_version ||..o{ release : "released as"
  release ||--|{ release_user_group : "granted to"
  user_group ||--o{ release_user_group : "receives"
  app_user ||..o{ consent : "chooses"
  mini_app_version ||..o{ consent : "asked in"
  app_user ||..o{ push_device : "uses"
  mini_app_version ||..o{ usage_event : "generates"
  request_type ||--o{ request_attribute : "defines"
  request_type ||--o{ request : "classifies"
  app_user ||..o{ request : "submits"
  department ||..o{ request : "department at submission"
  request ||--|{ request_value : "has"
  request_attribute ||--o{ request_value : "filled by"
  request ||--|{ request_history : "records"
  request ||--o{ request_notification : "triggers"
  request_history |o--o{ request_notification : "announced by"
```

Đủ 26 bảng, chỉ hiện tên. Các đường "ai làm" (`actor_id`, `uploaded_by`, `marked_by`, `reviewer_id`, `released_by`, `recipient_id`) được bỏ cho dễ đọc, có đủ ở bảy bước trên.

## Ràng buộc không hiện trên hình

- Duy nhất theo cặp: `request_value` (`request_id`, `request_attribute_id`), `request_attribute` (`request_type_id`, `code`), `user_group_membership` (`user_group_id`, `app_user_id`), `department_manager` (`department_id`, `app_user_id`), `release_user_group` (`release_id`, `user_group_id`), `mini_app_version` (`mini_app_id`, `version_number`).
- Mỗi mini-app có tối đa một phiên bản đang phát hành (FR-3.20) và một phiên bản đang chờ (FR-3.12).
- Chỉ thêm, không sửa: `audit_log`, `version_status_history`, `review_report`, `finding_mark`, `decision`, `consent`, `request_history`.

## Khác với specs, cần nhóm duyệt

| Chỗ khác | specs hiện tại | Bản này |
|---|---|---|
| Thuộc tính của đơn | Cột cố định trong `REQUEST`, ảnh ở bảng `INVOICE_IMAGE` | EAV: `request_type`, `request_attribute`, `request_value` |
| Thông báo của đơn | Không có bảng | `request_notification`, để mỗi lần đổi trạng thái chỉ báo một lần (FR-9.5). Thời điểm làm còn vướng MT-15 |
| Số quyết định của một phiên bản | Nhiều | Tối đa một, theo CT-07 và CT-08 |
| Báo cáo làm căn cứ của quyết định | Bắt buộc | Có thể trống khi duyệt tay ở đợt 1 |
| Phòng của người dùng | Bắt buộc | Có thể trống, theo E3 của UC-16 |
| Người đổi trạng thái | `actor`, mã người hoặc "hệ thống" | `actor_id`, trống là hệ thống |
| Cột thêm | Không có | `entry`, `min_host_version`, `package_size_bytes`, `uploaded_by`, `uploaded_at`, `largest_files`, `is_verified`, `target`, `copied_from_finding_id`, `signing_key_code`, `is_active`, `submitted_at` |
