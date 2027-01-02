# Mô hình dữ liệu

Vẽ từ bảng "Dữ liệu cần lưu" trong các file [entities](../entities/) (SRS v0.3 mục 6.4). **Tên tiếng Anh, khoá và số lượng ở hai đầu đường nối là đề xuất, chưa duyệt.** Tài liệu cơ sở dữ liệu sẽ chốt kiểu cột, index và ràng buộc.

Đường nối giữa hai context chỉ lưu mã. Module không đọc bảng của module khác, mà gọi qua `public.py`.

## catalog và review

```mermaid
erDiagram
  DEV_TEAM ||--o{ TEAM_MEMBERSHIP : "có các lần vào, ra"
  DEV_TEAM ||--o{ MINI_APP : "sở hữu"
  MINI_APP ||--o{ MINI_APP_VERSION : "có"
  MINI_APP_VERSION ||--|{ VERSION_STATUS_HISTORY : "ghi lại"
  MINI_APP_VERSION ||--o{ REVIEW_REPORT : "được kiểm"
  REVIEW_REPORT ||--o{ FINDING : "chứa"
  FINDING ||--o{ FINDING_MARK : "được đánh dấu"
  MINI_APP_VERSION ||--o{ DECISION : "được quyết định"
  REVIEW_REPORT ||--o{ DECISION : "là căn cứ của"
  TEAM_MEMBERSHIP {
    string user_id
    datetime joined_at
    datetime left_at "trống khi còn trong đội"
  }
  MINI_APP {
    string code UK "FR-3.2"
    string name
    string push_secret_hash
  }
  MINI_APP_VERSION {
    string version_number "duy nhất trong mini-app"
    string package_hash "không đổi sau khi tải lên"
    json permissions "quyền và lý do"
    json domains
    string status "9 trạng thái"
  }
  VERSION_STATUS_HISTORY {
    string from_status
    string to_status
    string actor "mã người hoặc hệ thống"
    datetime created_at
  }
  REVIEW_REPORT {
    string model
    string prompt_version
    json unchecked_files
    datetime created_at
  }
  FINDING {
    string code
    string severity
    string file
    int line
    string source "quét tĩnh hoặc AI"
  }
  FINDING_MARK {
    string mark
    string reason
    string marked_by
  }
  DECISION {
    string reviewer_id
    string outcome
    string reason
    json confirmed_files
  }
```

Giữ cả người đã rời đội để kiểm FR-7.7. Báo cáo, lần đánh dấu, quyết định và lịch sử trạng thái chỉ thêm, không sửa.

## identity, release và usage

```mermaid
erDiagram
  DEPARTMENT ||--o{ APP_USER : "gồm"
  DEPARTMENT }o--o{ APP_USER : "được quản lý bởi"
  USER_GROUP }o--o{ APP_USER : "có thành viên"
  RELEASE }o--|{ USER_GROUP : "cấp cho"
  MINI_APP_VERSION ||--o{ RELEASE : "được phát hành"
  APP_USER ||--o{ CONSENT : "chọn"
  MINI_APP_VERSION ||--o{ CONSENT : "được hỏi ở"
  APP_USER ||--o{ PUSH_DEVICE : "nhận thông báo ở"
  MINI_APP_VERSION ||--o{ USAGE_EVENT : "sinh ra"
  APP_USER ||--o{ AUDIT_LOG : "làm"
  APP_USER {
    string subject UK "mã từ hệ thống đăng nhập"
    string display_name
    json roles
  }
  RELEASE {
    string signature
    string released_by
    datetime released_at
  }
  CONSENT {
    string permission
    string reason_shown
    string choice
    datetime created_at
  }
  PUSH_DEVICE {
    string device_token "xoá khi đăng xuất"
  }
  USAGE_EVENT {
    string event_id UK "chống đếm hai lần"
    string kind "lượt mở hoặc lỗi"
    datetime occurred_at "giữ 90 ngày"
  }
  AUDIT_LOG {
    string action
    string target
    json old_value
    json new_value
    datetime created_at
  }
```

Không lưu mật khẩu. `USAGE_EVENT` không lưu người mở. `CONSENT` và `AUDIT_LOG` chỉ thêm. Phòng thuộc module `release` (QD-78), dù nối nhiều với người dùng. `PUSH_DEVICE` làm ở đợt 3 (QD-100).

## Máy chủ lưu đơn

```mermaid
erDiagram
  REQUEST ||--|{ REQUEST_HISTORY : "ghi lại"
  REQUEST ||--o| INVOICE_IMAGE : "kèm"
  REQUEST {
    string submission_id UK "gửi lại không trùng đơn"
    string kind "hoàn ứng hoặc nghỉ phép"
    string sender_id
    string department_id "phòng lúc gửi"
    decimal amount "chỉ đơn hoàn ứng"
    date invoice_date "chỉ đơn hoàn ứng"
    date leave_from "chỉ đơn nghỉ phép"
    date leave_to "chỉ đơn nghỉ phép"
    string status
  }
  REQUEST_HISTORY {
    string actor_id
    string new_status
    string reason
    datetime created_at
  }
  INVOICE_IMAGE {
    string hash "để báo nghi trùng"
    string location "file đã mã hoá trên R2, QD-102"
  }
```

Database riêng, không nối bảng với nền tảng. Mã người gửi và mã phòng lấy từ API (QD-78). Phần này nằm ở repo `superapp-miniapps` (QD-106).
