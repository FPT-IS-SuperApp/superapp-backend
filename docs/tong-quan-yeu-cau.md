# Tổng quan yêu cầu dự án Super App

Bản tóm tắt cho người mới, viết ngày 02/01/2027 từ `specs/` (SRS v0.3) và `docs/`. File này không thay cho spec: chỗ nào khác `specs/` thì `specs/` đúng.

## Dự án cần làm gì

Xây một app Android nội bộ chứa nhiều mini-app, cùng một quy trình kiểm duyệt có AI hỗ trợ.

Mỗi mini-app do một đội riêng viết bằng HTML, CSS, JavaScript và nộp dưới dạng gói `.zip`. Hiện gói được kiểm duyệt thủ công, tốn thời gian và dễ sót lỗi bảo mật hoặc lỗi khai báo quyền.

Sản phẩm gồm ba phần:

| Phần | Gồm |
|---|---|
| Nền tảng Super App | App chủ trên điện thoại, SDK cho mini-app, CMS để quản lý và phát hành |
| AI Agent kiểm duyệt | Pipeline quét gói, AI đọc mã và lập báo cáo rủi ro cho người duyệt |
| App con | Hoàn ứng chi phí, Nghỉ phép, Duyệt đơn, dùng chung một máy chủ lưu đơn |

Hai phần đầu theo đề bài 3 của FPT IS. Phần app con do nhóm đề xuất.

## Luồng chính

1. Đội phát triển đăng ký mini-app và nộp gói `.zip` trên CMS.
2. Pipeline kiểm cấu trúc gói, quét tĩnh, rồi AI lập báo cáo. Không bước nào chạy mã trong gói.
3. Người duyệt đọc báo cáo và mã, xử lý từng phát hiện mức Cao, rồi phê duyệt hoặc từ chối.
4. Quản trị viên phát hành cho một hoặc nhiều nhóm người dùng. Hệ thống ký gói.
5. App chủ tải gói, kiểm chữ ký rồi mới chạy. Mini-app xin quyền thì app hỏi người dùng.
6. CMS thống kê lượt mở và lỗi. Bản có vấn đề thì quản trị viên thu hồi.

Hình vẽ: [architecture.md](../specs/diagrams/architecture.md). Chín trạng thái của một phiên bản: [catalog.md](../specs/entities/catalog.md).

## Ai dùng

| Vai trò | Việc chính |
|---|---|
| Người dùng | Mở mini-app của nhóm mình, cho phép hoặc tắt quyền |
| Đội phát triển | Đăng ký mini-app, nộp gói, xem báo cáo và số liệu của đội mình |
| Người duyệt | Xem báo cáo và mã, phê duyệt hoặc từ chối |
| Quản trị viên | Phát hành, gỡ, thu hồi, quản lý nhóm, phòng, đội và vai trò |

Với đơn hoàn ứng và nghỉ phép còn có nhân viên, quản lý, quản lý cấp trên và kế toán. Họ đều là người dùng, khác nhau ở phòng và nhóm. Ma trận quyền đầy đủ: [actors-and-permissions.md](../specs/actors-and-permissions.md).

## Chín nhóm yêu cầu

Tổng cộng 164 yêu cầu chức năng, 20 yêu cầu phi chức năng, 17 use case và 231 tiêu chí nghiệm thu.

| Mã | Yêu cầu | Cần có | Số FR |
|---|---|---|---|
| [R1](../specs/business-requirements/R1-app-chu.md) | App chủ | Đăng nhập một lần, danh sách theo nhóm, tải và chạy mini-app, cô lập dữ liệu, đóng bản bị thu hồi | 27 |
| [R2](../specs/business-requirements/R2-sdk-js-bridge.md) | SDK và JS bridge | Ba quyền: thông tin người dùng, camera, thông báo. Hỏi, lưu và tắt được từng quyền | 28 |
| [R3](../specs/business-requirements/R3-cms.md) | CMS | Đăng ký, nhận gói, phát hành, thu hồi, quay lại bản cũ, quản lý tổ chức, nhật ký | 29 |
| [R4](../specs/business-requirements/R4-thong-ke-loi.md) | Thống kê và lỗi | Lượt mở, ba loại lỗi, lọc theo mini-app, phiên bản, thời gian. Không lưu người mở | 5 |
| [R5](../specs/business-requirements/R5-pipeline-quet-tinh.md) | Quét tĩnh | Kiểm gói và manifest, tìm bí mật ghi cứng, quyền và tên miền khai sai, mã không đọc được | 18 |
| [R6](../specs/business-requirements/R6-ai-agent.md) | AI Agent | Báo cáo có mức độ, file, dòng, giải thích, gợi ý. Che bí mật trước khi gửi LLM, chống câu lệnh giấu trong mã | 9 |
| [R7](../specs/business-requirements/R7-giao-dien-duyet.md) | Giao diện duyệt | Xem báo cáo cạnh mã, đánh dấu phát hiện, quyết định kèm lý do, lưu lịch sử | 18 |
| [R8](../specs/business-requirements/R8-do-do-chinh-xac.md) | Đo độ chính xác | So ba cách: chỉ quét, chỉ AI, kết hợp, trên bộ mẫu cài sẵn lỗi | 7 |
| [R9](../specs/business-requirements/R9-app-con-may-chu-don.md) | App con và máy chủ lưu đơn | Gửi, duyệt, huỷ đơn, xác nhận đã chi, thông báo cho đúng người | 23 |

## Luật không được vi phạm

- AI chỉ báo cáo, không phê duyệt và không phát hành (FR-6.5).
- Không ai duyệt gói của đội mình, kể cả khi đã rời đội sau lúc gói được tải lên (FR-7.7).
- Gói có bí mật thật do công cụ quét tìm thấy thì không được duyệt (FR-7.9).
- Mỗi mini-app có tối đa một bản đang phát hành (FR-3.20) và một bản đang chờ (FR-3.12).
- Thu hồi là vĩnh viễn (FR-3.10). Mini-app đang mở bị đóng trong tối đa 65 giây khi app hỏi được máy chủ, khoảng 5 phút khi không hỏi được.
- Mini-app chỉ gọi được tên miền đã khai và đã duyệt (FR-1.23), và không nhận token đăng nhập của app chủ (SEC-6).
- Nhật ký và lịch sử duyệt không sửa được từ CMS (FR-3.8, FR-7.4).
- Không ai tự duyệt hoặc tự xác nhận đơn của mình (FR-9.6).

## Ngưỡng phải đạt

| Nội dung | Ngưỡng | Mã |
|---|---|---|
| API danh sách mini-app | 95% yêu cầu xong trong 500 ms, 100 người dùng đồng thời | PERF-1 |
| Mở mini-app đã tải | Dưới 2 giây | PERF-2 |
| Tải và mở lần đầu | Dưới 6 giây, gói 5 MB, mạng 20 Mbps | PERF-3 |
| Có báo cáo rủi ro | 95% gói xong trong 10 phút | PERF-4 |
| Bản kết hợp quét và AI | Tìm được ít nhất 80% lỗi mức Cao, 70% tổng số lỗi, ít nhất 60% cảnh báo đúng | FR-8.7 |
| Giới hạn gói | 20 MB khi nén, 100 MB và 2.000 file sau giải nén | FR-5.2 |
| Thiết bị | Android 10 trở lên, CMS trên Chrome và Edge | UX-1, UX-2 |

Ngoài ra phải qua pentest (SEC-8), sao lưu và khôi phục được (OPS-4), có tài liệu cài đặt (OPS-2), video hướng dẫn và video demo (DOC-1, DOC-2). Đầy đủ ở [non-functional.md](../specs/non-functional.md). Các ngưỡng này còn là bản tạm, phần B của SRS sẽ viết lại.

## Ngoài phạm vi

iOS, mini-app viết bằng mã native, thanh toán trong mini-app, chuyển tiền thật khi hoàn ứng, chợ mini-app công khai, nhiều công ty dùng chung, phát hành dần cho một nhóm, chạy thử mini-app để kiểm hành vi, xoá mini-app hoặc chuyển sang đội khác. Lý do nằm ở [business-requirements/README.md](../specs/business-requirements/README.md).

## Công nghệ và repo

| Repo | Gồm | Công nghệ |
|---|---|---|
| `superapp-backend` | API, worker, và bản gốc của specs | Python, FastAPI, PostgreSQL |
| `superapp-web` | CMS và SDK | CMS dùng React |
| `superapp-mobile` | App chủ | Flutter |
| `superapp-miniapps` | Ba mini-app, máy chủ lưu đơn, bộ gói cài sẵn lỗi | Mini-app dùng HTML, CSS, JavaScript. Máy chủ lưu đơn: chưa kiểm |

Dùng chung: Keycloak để đăng nhập, Cloudflare R2 để lưu gói và ảnh hoá đơn, Firebase Cloud Messaging để gửi thông báo, một LLM bên ngoài hoặc nội bộ.

## Tiến độ

Nhóm 5 người, hạn 30/04/2027.

| Đợt | Trọng tâm |
|---|---|
| 1 | Duyệt tay, chưa có pipeline, bản duyệt chỉ để thử. Làm luồng hoàn ứng |
| 2 | Có pipeline. Bản không có báo cáo quét tĩnh đầy đủ thì không duyệt và không phát hành được |
| 3 | Nghỉ phép và thông báo từ máy chủ |

Việc gần nhất là change [demo-local](../openspec/changes/demo-local/proposal.md), cho buổi họp 06/01/2027: tải gói, duyệt và phát hành, mở trên app, hỏi quyền, thu hồi. Demo chưa có AI, quét tĩnh, ký gói và Keycloak.

Tới ngày 02/01/2027, repo backend mới có khung API, worker và PostgreSQL. Chưa có module nghiệp vụ nào và chưa việc nào của `demo-local` được đánh dấu xong. Lịch dự kiến từng sprint: [sprints.md](sprints.md).

## Còn chờ chốt

| Mã | Câu hỏi | Người trả lời |
|---|---|---|
| CH-01 | Đổi tên, mô tả, biểu tượng mini-app có phải duyệt không? | Huy |
| CH-02 | Ai xây ba mini-app và máy chủ lưu đơn? | Nhóm |
| CH-03 | Có đủ hai kế toán và hai quản lý cấp trên không? | Nhóm |
| CH-05 | Máy chủ demo đặt ở đâu, ai trả tiền? | Huy, mentor |
| CH-06 | Ai giữ module nào? | Huy |
| CH-09 | Ai trả phí LLM? | Mentor |
| CH-10 | Ngày bảo vệ là ngày nào? | Mentor |

SRS đã tạm chọn phương án cho CH-01 đến CH-03, nhưng sổ quyết định vẫn để mở (MT-6). Một mâu thuẫn ảnh hưởng tới thứ tự làm việc là MT-15: luồng duyệt đơn ở đợt 1 đòi có thông báo, còn thông báo lại xếp vào đợt 3. Danh sách đầy đủ ở [decisions.md](decisions.md), rủi ro ở [constraints-and-risks.md](constraints-and-risks.md).
