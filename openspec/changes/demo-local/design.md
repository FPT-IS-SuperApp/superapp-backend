# Thiết kế: demo local, phần backend

## Context

Repo đã có FastAPI, worker đọc bảng `jobs`, Postgres 17, Alembic và test so khớp `openapi.yaml` với app. Kiến trúc v0.2 chia backend thành bốn module. Demo giữ hướng đó nhưng làm ít hơn.

## Goals / Non-Goals

**Goals**

- Một lệnh `docker compose up --build` là có API, worker, database và dữ liệu mẫu.
- CMS và app chỉ cần đọc file này là làm song song được.
- Chuyển sang Keycloak, R2 và ký gói mà không phải đổi luồng nghiệp vụ.

**Non-Goals**

- Đưa demo lên Internet. Chế độ demo không có mật khẩu.
- Chịu tải, chạy nhiều máy chủ.

## Decisions

### 1. Hợp đồng API

Mọi endpoint trừ hai dòng đầu cần header `Authorization: Bearer <accessToken>`. JSON dùng camelCase. Thời điểm theo ISO 8601, giờ UTC.

| Method và đường dẫn | operationId | Ai gọi | Trả về |
| --- | --- | --- | --- |
| `GET /auth/demo-accounts` | `listDemoAccounts` | Chưa đăng nhập | 200 `User[]` |
| `POST /auth/demo-login` | `demoLogin` | Chưa đăng nhập | 200 `Session` |
| `POST /auth/logout` | `logout` | Mọi người | 204 |
| `GET /me` | `getMe` | Mọi người | 200 `User` |
| `GET /mini-apps` | `listMiniApps` | Ba vai trò CMS | 200 `MiniApp[]` |
| `POST /mini-apps` | `registerMiniApp` | Đội phát triển | 201 `MiniApp` |
| `GET /mini-apps/{code}/versions` | `listVersions` | Ba vai trò CMS | 200 `Version[]` |
| `POST /mini-apps/{code}/versions` | `uploadVersion` | Đội sở hữu | 202 `Version` |
| `GET /versions/{versionId}` | `getVersion` | Ba vai trò CMS | 200 `VersionDetail` |
| `GET /reviews/pending` | `listPendingVersions` | Người duyệt | 200 `Version[]` |
| `POST /versions/{versionId}/decision` | `decideVersion` | Người duyệt | 200 `VersionDetail` |
| `GET /user-groups` | `listUserGroups` | Quản trị viên | 200 `UserGroup[]` |
| `POST /versions/{versionId}/release` | `releaseVersion` | Quản trị viên | 200 `VersionDetail` |
| `POST /versions/{versionId}/revoke` | `revokeVersion` | Quản trị viên | 200 `VersionDetail` |
| `GET /app/mini-apps` | `listMyMiniApps` | App chủ | 200 `AppMiniApp[]` |
| `GET /app/mini-apps/{code}/launch` | `getLaunchInfo` | App chủ | 200 `LaunchInfo` |
| `GET /app/versions/{versionId}/package` | `downloadPackage` | App chủ | 200 `application/zip` |
| `POST /app/mini-apps/{code}/consents` | `recordConsent` | App chủ | 201 `Consent` |

Dữ liệu gửi lên:

| operationId | Nội dung |
| --- | --- |
| `demoLogin` | JSON `{ username }` |
| `registerMiniApp` | `multipart/form-data`: `code`, `name`, `description`, `icon` |
| `uploadVersion` | `multipart/form-data`: `version`, `file` |
| `decideVersion` | JSON `{ decision: "approve" \| "reject", reason? }` |
| `releaseVersion` | JSON `{ groupIds: string[] }` |
| `revokeVersion` | JSON `{ reason }` |
| `recordConsent` | JSON `{ versionId, permission, choice: "granted" \| "denied" }` |

Kiểu dữ liệu. Dấu `?` nghĩa là có thể `null`.

| Tên | Trường |
| --- | --- |
| `User` | `id`, `username`, `displayName`, `roles[]`, `groups[]` (`id`, `name`), `team?` (`id`, `name`) |
| `Session` | `accessToken`, `expiresAt`, `user` |
| `MiniApp` | `code`, `name`, `description`, `iconDataUri`, `team`, `releasedVersion?` |
| `Version` | `id`, `miniAppCode`, `miniAppName`, `teamName`, `version`, `status`, `sizeBytes`, `uploadedBy`, `uploadedAt` |
| `VersionDetail` | Như `Version`, thêm `miniAppDescription`, `iconDataUri`, `sha256`, `permissions[]` (`name`, `reason`), `domains[]`, `minHostVersion?`, `files[]` (`path`, `sizeBytes`), `checkErrors[]` (`code`, `target`, `message`), `releasedGroups[]`, `transitions[]` (`from?`, `to`, `actor`, `reason?`, `at`) |
| `UserGroup` | `id`, `name`, `memberCount` |
| `AppMiniApp` | `code`, `name`, `description`, `iconDataUri`, `teamName` |
| `LaunchInfo` | `versionId`, `version`, `name`, `teamName`, `entry`, `sha256`, `sizeBytes`, `minHostVersion`, `permissions[]`, `domains[]`, `consents[]` |
| `Consent` | `permission`, `choice`, `reason`, `decidedAt` |
| `Error` | `detail` (câu tiếng Việt cho người đọc), `code` (mã cho máy đọc) |

`roles` nhận `admin`, `reviewer`, `developer`, `user`. `actor` là tên hiển thị, hoặc `system`.

### 2. Mã lỗi

| HTTP | `code` | Khi nào |
| --- | --- | --- |
| 401 | `unauthenticated` | Thiếu token, token sai hoặc hết hạn |
| 403 | `forbidden` | Sai vai trò, không thuộc đội |
| 403 | `own_team` | Duyệt gói của đội mình |
| 403 | `no_access` | Người dùng app không thuộc nhóm được cấp |
| 404 | `not_found` | Không có đối tượng, hoặc mini-app chưa từng phát hành |
| 409 | `code_taken` | Mã mini-app đã có |
| 409 | `version_pending` | Đang có phiên bản chờ |
| 409 | `version_not_allowed` | Số phiên bản đã dùng hoặc không đủ lớn |
| 409 | `state_changed` | Trạng thái phiên bản không cho thao tác này |
| 410 | `revoked` | Phiên bản phát hành gần nhất đã bị thu hồi |
| 413 | `package_too_large` | Gói quá 20.000.000 byte |
| 422 | `validation_error` | Dữ liệu sai mẫu |
| 503 | `storage_unavailable` | Kho gói không ghi hoặc đọc được |

Lỗi 422 mặc định của FastAPI phải đổi về cùng mẫu `Error`.

### 3. Trạng thái phiên bản

Cột trạng thái khai đủ chín giá trị của SRS mục 2.5 để sau này không phải đổi.

| Giá trị | Tiếng Việt | Demo có dùng |
| --- | --- | --- |
| `checking` | Đang kiểm tra | Có |
| `check_failed` | Kiểm tra lỗi | Có |
| `pending_review` | Chờ duyệt | Có |
| `approved` | Đã duyệt | Có |
| `released` | Đang phát hành | Có |
| `invalid` | Không hợp lệ | Có |
| `rejected` | Bị từ chối | Có |
| `revoked` | Đã thu hồi | Có |
| `withdrawn` | Đã rút | Chưa |

Mỗi lần đổi trạng thái dùng `UPDATE ... WHERE status = <trạng thái cũ>` trong cùng giao dịch với dòng lịch sử. Không có dòng nào được sửa thì trả `state_changed`. Hai ràng buộc duy nhất có điều kiện ở database giữ luật một bản đang phát hành và một bản đang chờ cho mỗi mini-app.

### 4. Bảng dữ liệu

Bảng mới: `users`, `user_roles`, `sessions`, `dev_teams`, `dev_team_members`, `user_groups`, `user_group_members`, `mini_apps`, `versions`, `version_transitions`, `decisions`, `releases`, `release_groups`, `consents`. `dev_team_members` có thời điểm vào và ra để kiểm FR-7.7. Demo để chung schema `public`. Tách schema theo module làm sau khi chốt câu 5 vòng 2.

### 5. Đăng nhập tạm

Token là chuỗi ngẫu nhiên 32 byte, database chỉ lưu mã băm, hạn 12 giờ. Phần kiểm người dùng nằm trong một dependency duy nhất, nên khi có Keycloak chỉ thay dependency này.

Hai endpoint đăng nhập chỉ chạy khi `DEMO_MODE=true`. Mặc định là `false`, `compose.yaml` bật sẵn, `railway.ts` để `false`.

### 6. Kho gói

Interface `PackageStore` có hai hàm `put(key, stream)` và `open(key)`. Bản demo ghi vào `PACKAGE_DIR`: ghi file tạm rồi đổi tên, để không có file dở dang. Khoá file do máy chủ sinh, không dùng tên file người dùng gửi. Lưu file trước, ghi database sau. Bản R2 thêm một lớp mới, không sửa nơi gọi.

### 7. Kiểm gói

API chỉ kiểm dung lượng và tính SHA-256, không mở file `.zip` (QD-44). Phiên bản và job `check_package` ghi trong một giao dịch.

Worker đọc gói bằng `zipfile`, không ghi nội dung ra đĩa và không chạy mã. Dung lượng giải nén được đếm theo byte đọc thật, không tin số ghi trong file zip. Lỗi của gói cho kết quả `invalid`. Lỗi của hệ thống cho kết quả `check_failed`, thử một lần, chưa thử lại ba lần như FR-5.10. Handler tự ghi trạng thái này, vì worker hiện bỏ thay đổi của handler khi có exception.

Schema manifest đặt ở `schemas/manifest.schema.json`, là bản gốc cho cả ba repo.

### 8. Dữ liệu mẫu

Lệnh `python -m app.demo seed` nạp dữ liệu và chạy lại nhiều lần không sinh trùng. Lệnh `python -m app.demo reset` xoá dữ liệu và gói rồi nạp lại. Cả hai từ chối chạy khi `DEMO_MODE` khác `true`.

| Tài khoản | Vai trò | Đội | Nhóm |
| --- | --- | --- | --- |
| `an` (An) | Người dùng | Không | Kinh doanh |
| `binh` (Bình) | Đội phát triển, người dùng | Alpha | Kỹ thuật |
| `chi` (Chi) | Người duyệt, người dùng | Không | Kỹ thuật |
| `dung` (Dung) | Quản trị viên, người dùng | Không | Kỹ thuật |

Nhờ vậy, phát hành cho nhóm Kinh doanh thì An thấy mini-app, còn Bình thì không.

### 9. App trên điện thoại gọi API

API vẫn chỉ mở ở `127.0.0.1:8000`. Điện thoại cắm USB dùng `adb reverse tcp:8000 tcp:8000` để gọi `http://localhost:8000`. Cách này không mở API không mật khẩu ra mạng Wi-Fi.

## Risks / Trade-offs

- Đăng nhập không mật khẩu bị bật nhầm trên máy chủ thật: mặc định tắt, có test cho trường hợp tắt.
- Worker đọc gói lạ ngay trong tiến trình có mật khẩu database: chỉ dùng gói của nhóm tới khi có container `scanner`.
- Mã băm và gói cùng đến từ một API: chỉ phát hiện được gói hỏng trên đường tải hoặc trên máy. Ký gói là việc kế tiếp sau demo.
- Phiên bản ở "Kiểm tra lỗi" chặn gói mới, mà demo chưa có nút chạy lại: dùng lệnh `reset`.

## Migration Plan

Chỉ thêm bảng. Quay lại bằng `alembic downgrade` về bản `create_jobs`.

## Open Questions

- GD-1 đến GD-7 đã chốt (QD-107).
- Ai tạo bucket R2 và giữ khoá?
