# Mô hình dữ liệu

Vẽ từ bảng "Dữ liệu cần lưu" trong các file [entities](../entities/) (SRS v0.3 mục 6.4), bổ sung cột theo FR và QD. **Tên tiếng Anh, khoá, bảng nối và số lượng ở hai đầu đường nối là đề xuất, chưa duyệt.** Kiểu cột, index và ràng buộc thì chốt ở LLD của từng module.

- Mỗi bảng thuộc đúng một module. Module không đọc bảng của module khác, mà gọi qua `public.py`.
- Cột ghi "mã, từ ..." trỏ sang module khác: chỉ lưu mã, không có đường nối trong hình của module.
- `PK` là khoá chính, `FK` là khoá ngoại trong cùng module, `UK` là duy nhất.

| Module | Bảng | Hình |
|---|---|---|
| `catalog` | DEV_TEAM, DEV_TEAM_MEMBER, MINI_APP, MINI_APP_VERSION, VERSION_TRANSITION | [catalog](#catalog) |
| `review` | REVIEW_REPORT, FINDING, FINDING_MARK, DECISION | [review](#review) |
| `release` | RELEASE, RELEASE_GROUP, USER_GROUP, USER_GROUP_MEMBER, DEPARTMENT, DEPARTMENT_MEMBER, DEPARTMENT_MANAGER, CONSENT, PUSH_DEVICE | [release](#release) |
| `shared` | APP_USER, USER_ROLE, AUDIT_LOG, ADMIN_BOOTSTRAP, JOB | [shared và usage](#shared-và-usage) |
| `usage` | USAGE_EVENT | [shared và usage](#shared-và-usage) |
| Máy chủ lưu đơn (`superapp-miniapps`) | REQUEST, REQUEST_HISTORY, INVOICE_IMAGE | [Máy chủ lưu đơn](#máy-chủ-lưu-đơn) |

Tên bảng thật là dạng số nhiều của tên trong hình, theo `design.md` của change `demo-local`. Hai tên khác: APP_USER là `users`, MINI_APP_VERSION là `versions`. Change đó còn có bảng `sessions` cho đăng nhập tạm, không vẽ ở đây vì Keycloak sẽ thay.

## Tổng quan nền tảng

```mermaid
erDiagram
  DEV_TEAM ||--o{ MINI_APP : "sở hữu"
  MINI_APP ||--o{ MINI_APP_VERSION : "có"
  MINI_APP_VERSION ||--o{ REVIEW_REPORT : "được kiểm"
  REVIEW_REPORT ||--o{ FINDING : "chứa"
  REVIEW_REPORT |o--o{ DECISION : "là căn cứ của"
  MINI_APP_VERSION ||--o{ DECISION : "được quyết định"
  MINI_APP_VERSION ||--o{ RELEASE : "được phát hành"
  RELEASE }o--|{ USER_GROUP : "cấp cho"
  USER_GROUP }o--o{ APP_USER : "có thành viên"
  DEPARTMENT ||--o{ APP_USER : "gồm"
  DEV_TEAM }o--o{ APP_USER : "có thành viên"
  APP_USER ||--o{ CONSENT : "chọn"
  MINI_APP ||--o{ CONSENT : "xin quyền"
  MINI_APP_VERSION ||--o{ USAGE_EVENT : "sinh ra"
```

Hình này gộp mọi module để nhìn quan hệ nghiệp vụ, đã bỏ bảng nối và bảng lịch sử. Lấy từ các file entities.

## catalog

```mermaid
erDiagram
  DEV_TEAM ||--o{ DEV_TEAM_MEMBER : "có các lần vào, ra"
  DEV_TEAM ||--o{ MINI_APP : "sở hữu"
  MINI_APP ||--o{ MINI_APP_VERSION : "có"
  MINI_APP_VERSION ||--|{ VERSION_TRANSITION : "ghi lại"
  DEV_TEAM {
    int id PK
    string name
  }
  DEV_TEAM_MEMBER {
    int id PK
    int dev_team_id FK
    int user_id "mã, từ shared"
    datetime joined_at
    datetime left_at "trống khi còn trong đội"
  }
  MINI_APP {
    int id PK
    int dev_team_id FK
    string code UK "FR-3.2"
    string name "không đổi sau khi đăng ký"
    string description
    string icon
    string push_secret_hash "trống khi chưa có khoá hoặc đã thu hồi"
  }
  MINI_APP_VERSION {
    int id PK
    int mini_app_id FK
    string version_number "duy nhất trong mini-app"
    string package_location "vị trí trong kho gói"
    string package_hash
    int package_size
    string min_host_version "FR-1.16"
    json permissions "quyền và lý do"
    json domains
    string status "9 trạng thái"
    int uploaded_by "mã, từ shared, FR-7.5"
    datetime uploaded_at "dùng cho FR-7.7"
  }
  VERSION_TRANSITION {
    int id PK
    int version_id FK
    string transition "CT-01 đến CT-14"
    string from_status "trống ở CT-01"
    string to_status
    int actor_id "mã, từ shared, trống khi là hệ thống"
    string reason
    json details "phần lưu thêm của bảng CT"
    datetime created_at
  }
```

Giữ cả người đã rời đội để kiểm FR-7.7. Lịch sử trạng thái chỉ thêm, không sửa. Hai luật "một bản đang phát hành" (FR-3.20) và "một bản chờ" (FR-3.12) tính theo `mini_app_id` và `status`. Lấy từ [entities/catalog.md](../entities/catalog.md).

## review

```mermaid
erDiagram
  REVIEW_REPORT ||--o{ FINDING : "chứa"
  FINDING ||--o{ FINDING_MARK : "được đánh dấu"
  FINDING |o--o{ FINDING : "được chép sang báo cáo sau"
  REVIEW_REPORT |o--o{ DECISION : "là căn cứ của"
  REVIEW_REPORT {
    int id PK
    int version_id "mã, từ catalog"
    string model "trống khi AI không chạy"
    string prompt_version
    boolean static_scan_complete "FR-3.28, FR-7.10"
    json unchecked_files "FR-6.3"
    datetime created_at
  }
  FINDING {
    int id PK
    int report_id FK
    int copied_from_id FK "FR-7.14, trống khi mới tìm thấy"
    string code "finding-codes.md"
    string severity
    string source "quét tĩnh hoặc AI"
    string file
    int line
    string snippet "bí mật đã che"
    string explanation
    string suggestion
    boolean verified "FR-6.2"
  }
  FINDING_MARK {
    int id PK
    int finding_id FK
    string mark "false_positive, risk_accepted, confirmed_secret"
    string reason
    int marked_by "mã, từ shared"
    datetime created_at
  }
  DECISION {
    int id PK
    int version_id "mã, từ catalog"
    int report_id FK "báo cáo mới nhất lúc duyệt, trống khi duyệt tay ở đợt 1"
    int reviewer_id "mã, từ shared"
    string outcome "phê duyệt hoặc từ chối"
    string reason "khi FR-7.3 bắt buộc"
    json confirmed_files "FR-7.11"
    datetime created_at
  }
```

Cả bốn bảng chỉ thêm, không sửa. DECISION lưu thẳng mã phiên bản, vì phiên bản duyệt tay ở đợt 1 chưa có báo cáo (FR-3.28). Lấy từ [entities/review.md](../entities/review.md).

## release

```mermaid
erDiagram
  RELEASE ||--|{ RELEASE_GROUP : "cấp cho"
  USER_GROUP ||--o{ RELEASE_GROUP : "được cấp"
  USER_GROUP ||--o{ USER_GROUP_MEMBER : "có"
  DEPARTMENT ||--o{ DEPARTMENT_MEMBER : "gồm"
  DEPARTMENT ||--o{ DEPARTMENT_MANAGER : "được quản lý bởi"
  RELEASE {
    int id PK
    int version_id "mã, từ catalog"
    string signature
    int released_by "mã, từ shared"
    datetime released_at
  }
  RELEASE_GROUP {
    int release_id PK, FK
    int group_id PK, FK
  }
  USER_GROUP {
    int id PK
    string name
  }
  USER_GROUP_MEMBER {
    int group_id PK, FK
    int user_id PK "mã, từ shared"
  }
  DEPARTMENT {
    int id PK
    string name
  }
  DEPARTMENT_MEMBER {
    int user_id PK "mã, từ shared, mỗi người một phòng"
    int department_id FK
  }
  DEPARTMENT_MANAGER {
    int department_id PK, FK
    int user_id PK "mã, từ shared"
  }
  CONSENT {
    int id PK
    int user_id "mã, từ shared"
    int mini_app_id "mã, từ catalog"
    int version_id "mã, từ catalog"
    string permission
    string reason_shown
    string choice "đồng ý hoặc từ chối, tắt là từ chối"
    datetime created_at
  }
  PUSH_DEVICE {
    int id PK
    int user_id "mã, từ shared"
    string device_token UK
  }
```

Phát hành lại một bản cũ thì thêm một dòng RELEASE mới. Bản bị thay thế hoặc gỡ giữ danh sách nhóm cuối cùng (QD-45). CONSENT chỉ thêm, dòng mới nhất theo người, mini-app và quyền là lựa chọn hiện tại. Phòng nằm ở `release` (QD-78), nên việc ai thuộc phòng nào cũng để ở đây, không để cột phòng trong APP_USER. PUSH_DEVICE xoá khi đăng xuất (FR-2.25), làm ở đợt 3 (QD-100). Lấy từ [entities/release.md](../entities/release.md).

## shared và usage

```mermaid
erDiagram
  APP_USER ||--o{ USER_ROLE : "giữ"
  APP_USER |o--o{ AUDIT_LOG : "làm"
  APP_USER {
    int id PK
    string subject UK "mã từ hệ thống đăng nhập"
    string display_name "QD-29, thay bằng mã ẩn danh khi xoá tài khoản"
  }
  USER_ROLE {
    int user_id PK, FK
    string role PK "developer, reviewer, admin"
  }
  AUDIT_LOG {
    int id PK
    int actor_id FK "trống khi là hệ thống"
    string action
    string target_type
    string target_id
    json old_value
    json new_value
    datetime created_at
  }
  ADMIN_BOOTSTRAP {
    string config_value PK "mỗi giá trị dùng một lần, FR-3.23"
    datetime used_at
  }
  JOB {
    int id PK
    string type
    json payload
    string status "pending, done, failed"
    string error
    datetime created_at
    datetime finished_at
  }
  USAGE_EVENT {
    string event_id PK "do app tạo, chống đếm hai lần"
    int mini_app_id "mã, từ catalog"
    int version_id "mã, từ catalog"
    string kind "lượt mở hoặc loại lỗi"
    string error_message "trống khi là lượt mở"
    datetime occurred_at "giữ 90 ngày"
  }
```

JOB là bảng duy nhất đã có thật (`jobs` trong `app/models.py`). Không lưu mật khẩu. Ai cũng có vai trò người dùng nên USER_ROLE không lưu vai trò này. AUDIT_LOG chỉ thêm và chỉ lưu mã người, không chép tên (QD-29). USAGE_EVENT không lưu người mở (FR-4.5). Lấy từ [entities/identity.md](../entities/identity.md) và [entities/usage.md](../entities/usage.md).

## Máy chủ lưu đơn

```mermaid
erDiagram
  REQUEST ||--|{ REQUEST_HISTORY : "ghi lại"
  REQUEST ||--o| INVOICE_IMAGE : "kèm"
  REQUEST {
    int id PK
    string submission_id UK "gửi lại không trùng đơn, FR-9.8"
    string kind "hoàn ứng hoặc nghỉ phép"
    string sender_id "mã, từ nền tảng"
    string department_id "phòng lúc gửi, FR-9.10"
    string reason
    int amount "VND, chỉ đơn hoàn ứng"
    date invoice_date "chỉ đơn hoàn ứng"
    date leave_from "chỉ đơn nghỉ phép"
    date leave_to "chỉ đơn nghỉ phép"
    string status "FR-9.2, FR-9.7"
    datetime created_at
    datetime escalated_at "đã nhắc và báo cấp trên, FR-9.15"
  }
  REQUEST_HISTORY {
    int id PK
    int request_id FK
    string actor_id "mã, từ nền tảng"
    string new_status
    string reason
    datetime created_at
  }
  INVOICE_IMAGE {
    int request_id PK, FK
    string hash "để báo nghi trùng, FR-9.18"
    string content_type "JPEG hoặc PNG"
    int size
    string location "file đã mã hoá trên R2, QD-102"
  }
```

Database riêng, không nối bảng với nền tảng. Mã người và mã phòng lấy từ API (QD-78). Lịch sử chỉ thêm, không sửa. Phần này nằm ở repo `superapp-miniapps` (QD-106). Lấy từ [entities/request.md](../entities/request.md).

## Chỗ cần nhóm chốt

| Câu hỏi | Vì sao cần |
|---|---|
| Nền tảng có lưu trạng thái khoá tài khoản không, hay chỉ hỏi Keycloak? | FR-2.28 và FR-3.23 cần biết tài khoản còn hoạt động không. Hình chưa có cột này. |
| RELEASE có lưu mã khoá đã ký không? | FR-1.27 thu hồi theo khoá và ký lại bằng khoá dự phòng. Hình mới có chữ ký. |
| Xoá một nhóm chỉ còn nằm ở bản phát hành cũ thì làm gì với RELEASE_GROUP? | FR-3.18 chỉ chặn khi nhóm đang được cấp cho bản đang phát hành, còn QD-45 giữ danh sách nhóm của bản cũ. |
| Nhận ra nhóm kế toán và nhóm quản lý cấp trên bằng gì? | FR-3.27 và FR-9.3 cần đúng hai nhóm này. Nhận theo tên thì đổi tên nhóm là hỏng. |
