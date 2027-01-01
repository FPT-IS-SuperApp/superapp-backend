# Hệ thống bên ngoài và giấy phép

| Hệ thống | Dùng để | Cách kết nối |
|---|---|---|
| Hệ thống đăng nhập (Keycloak) | Đăng nhập app chủ và CMS | OpenID Connect |
| LLM | AI Agent đọc mã nguồn | Chỉ worker kiểm duyệt gọi, chọn LLM bên ngoài hoặc nội bộ bằng cấu hình |
| Kho gói | Lưu file .zip theo phiên bản. Cloudflare R2 | API theo chuẩn S3 |
| Kho ảnh hoá đơn | Lưu ảnh hoá đơn, tách khỏi kho gói. Cloudflare R2 | API theo chuẩn S3, chỉ máy chủ lưu đơn truy cập |
| Công cụ quét theo quy tắc | Phân tích tĩnh và làm mốc so sánh | Bộ quét gọi, đề xuất Semgrep và Gitleaks |
| Firebase Cloud Messaging | Chuyển thông báo tới máy khi app đang đóng | API của Firebase, chỉ máy chủ nền tảng gọi |
| Máy chủ lưu đơn | Lưu và xử lý đơn của ba mini-app | API, kiểm token danh tính của mini-app |

Các thành phần dưới đây là đề xuất, việc YC-03 sẽ chốt. Giấy phép đọc từ trang của từng dự án ngày 31/12/2026.

| Thành phần | Dùng cho | Giấy phép | Lưu ý |
|---|---|---|---|
| Flutter | App chủ | BSD-3-Clause | |
| flutter_inappwebview | WebView và JS bridge | Apache-2.0 | |
| React | CMS | MIT | |
| FastAPI | API | MIT | |
| Keycloak | Đăng nhập | Apache-2.0 | |
| PostgreSQL | Dữ liệu, hàng đợi | PostgreSQL License | |
| Semgrep | Phân tích tĩnh | LGPL-2.1 | Bộ luật có sẵn chỉ cho dùng nội bộ, không cho phân phối lại. Nhóm dự kiến tự viết luật. |
| Gitleaks | Tìm bí mật ghi cứng | MIT | |
| k6 | Đo tải | AGPL-3.0 | Chỉ dùng để kiểm thử, không đóng gói vào sản phẩm. |
| ZAP | Hỗ trợ pentest | Apache-2.0 | Chỉ dùng để kiểm thử. |
| LLM | AI Agent | Chưa chọn | Cần đọc điều khoản về dữ liệu gửi đi trước khi chọn. |

> [MÂU THUẪN: MT-1. SRS coi Cloudflare R2 là kho gói đã chốt. QD-63 và QD-69 còn chờ mentor trả lời CH-04, nhánh kia là thư mục trên ổ đĩa máy chủ.]

> [MÂU THUẪN: MT-2. SRS lưu ảnh hoá đơn trên Cloudflare R2. QD-98 (đề xuất) giữ ảnh trên máy chủ lưu đơn, không đưa lên dịch vụ nước ngoài.]

> [MÂU THUẪN: MT-3. SRS gửi thông báo từ máy chủ qua Firebase. QD-19 chỉ cho hiện thông báo trên máy. SRS mục 6.7 nói nhóm đã đổi QD-19, sổ chưa ghi.]

> [MÂU THUẪN: MT-14. Kiến trúc v0.2 (ADR-7, mục 10.1) để Keycloak chờ M2 và bỏ container này nếu công ty có SSO. QD-75 đã chốt giữ Keycloak ở cả hai nhánh.]
