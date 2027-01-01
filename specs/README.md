# specs: bản gốc nghiệp vụ của Super App

Thư mục này là bản gốc của yêu cầu, use case, entity và tiêu chí nghiệm thu cho cả ba repo. `superapp-web` và `superapp-mobile` trỏ sang đây, không chép lại. SRS bản docx chỉ còn để tra cứu, không sửa nữa.

Tài liệu này mô tả yêu cầu của nền tảng Super App và AI Agent kiểm duyệt mini-app: ai làm được gì, một phiên bản mini-app đi qua những trạng thái nào, và kiểm từng yêu cầu ra sao. Đây là căn cứ chung để thống nhất phạm vi, nhóm phát triển thiết kế và người kiểm thử viết test case.

Bản 0.3 có 164 yêu cầu chức năng, 20 yêu cầu phi chức năng, 17 use case và 230 tiêu chí nghiệm thu. Sau khi chuyển vào repo, QD-102 thêm AC-16.14, tổng là 231 tiêu chí. Bản này lấy SRS v0.2 phần A làm gốc. Các phương án nhóm đã chọn nằm ở mục 5.2.

Năm quyết định lớn:

1. AI chỉ báo cáo, người duyệt chịu trách nhiệm: AI không tự chặn gói nào. Người duyệt phải xử lý từng phát hiện mức Cao. Bí mật do công cụ quét tìm thấy mà là thật thì gói không được duyệt.
2. Thu hồi là cấm vĩnh viễn và đóng cả mini-app đang mở: Tối đa 65 giây khi app hỏi được máy chủ, khoảng 5 phút khi không hỏi được.
3. Mỗi mini-app chỉ có một bản đang phát hành: Không phát hành thử cho một nhóm. Muốn thử thì đăng ký mini-app mã riêng.
4. Một người duyệt là đủ, nhưng không được thuộc đội làm ra gói: Người đó được tự phát hành nếu cũng là quản trị viên. Đây là rủi ro đã chấp nhận, xem RR-01.
5. Người dùng đồng ý theo từng mục đích và tắt lại được: Bản mới đổi lý do xin quyền thì hỏi lại.

## Đọc theo bốn tầng

| Tầng | Câu hỏi | Nơi đặt |
|---|---|---|
| 1. Yêu cầu nghiệp vụ | Vì sao làm? | `business-requirements/`, có bảng FR |
| 2. Use case | Ai làm gì? | `use-cases/<context>/` |
| 3. Entity | Nói về danh từ nào, luật nào luôn đúng? | `entities/<context>.md` |
| 4. Tiêu chí nghiệm thu | Xong đúng là thế nào? | Bảng AC ở cuối mỗi file use case |

`specs/` ghi nghiệp vụ **muốn** gì, gồm cả phần chưa làm. `openspec/specs/` ghi hệ thống **đang chạy** thế nào. Muốn biết một AC đã chạy chưa thì tìm mã AC đó trong `openspec/specs/` của ba repo.

Các file còn lại: [glossary.md](glossary.md), [actors-and-permissions.md](actors-and-permissions.md), [non-functional.md](non-functional.md), [mini-app-package.md](mini-app-package.md), [finding-codes.md](finding-codes.md), [diagrams/](diagrams/).

## Đánh mã

- R và UC khai ở trường `id` đầu file. FR khai ở cột đầu bảng trong file R. AC khai ở cột đầu bảng trong file UC. Nơi khác chỉ dẫn mã.
- Mã mới lấy số kế tiếp. Số đã bỏ không dùng lại.
- Viết file mới từ `_template.md` trong cùng thư mục. Bảng mọi loại mẫu: [docs/README.md](../docs/README.md).
- Chạy `node scripts/check-trace.mjs` để kiểm mã.

Mã đã bỏ: UC-13, UC-15. UC-13 gộp vào UC-01, UC-15 thành UC-12.

Frontmatter của use case:

- `requirements` và `stories` lấy từ SRS. SRS ghi "App con" thì ở đây là R9. Hai mã story S5 và S16 không có trong SRS v0.3.
- `repos` là **đề xuất, chưa duyệt**: repo nào phải có code để use case chạy được. Máy chủ lưu đơn (UC-16 đến UC-19) chưa có repo được chốt, xem [entities/request.md](entities/request.md).
- Bảng AC có thể dẫn FR của R khác với `requirements`. Trường này chép đúng SRS, không tự thêm.

## Ai được sửa

BA và SA sửa qua spec PR. Cách làm nằm ở [docs/workflow.md](../docs/workflow.md).

Dòng bắt đầu bằng `[MÂU THUẪN: MT-n` là chỗ hai nguồn nói khác nhau và chưa ai chốt. Bảng gom ở cuối [docs/decisions.md](../docs/decisions.md). Gặp dòng này thì hỏi, không tự chọn một bên.

## Tên trong ví dụ

Tên trong ví dụ: An là người dùng, thuộc phòng Kinh doanh. Bình thuộc đội phát triển, Chi là người duyệt, Dung và Giang là quản trị viên. Hoa là quản lý phòng Kinh doanh, Nam là quản lý phòng Kỹ thuật, Lan và Minh là quản lý cấp trên, Thu và Vy là kế toán. X, Y, Z là mini-app.

## Số mục của SRS cũ

17 use case ở mục 3.1 đến 3.17, yêu cầu chức năng ở các mục sau đó. Mỗi tiêu chí nghiệm thu có mã AC-\<use case>.\<số>, người kiểm thử viết test case theo mã này.

Câu chữ chép nguyên nên vẫn còn nhắc số mục của SRS. Tra ở đây:

| Mục SRS | Nay nằm ở |
|---|---|
| 1.1, 6.7, 6.8 | File này |
| 1.2 | `specs/glossary.md` |
| 2.1 | `specs/business-requirements/README.md`, hình ở `specs/diagrams/architecture.md` |
| 2.2, 2.4 | `specs/actors-and-permissions.md` |
| 2.3 | `specs/diagrams/use-cases.md` |
| 2.5 | `specs/entities/catalog.md` |
| 3.1 đến 3.17 | `specs/use-cases/` |
| 3.18 đến 3.26 | `specs/business-requirements/`, theo thứ tự R1 đến R9. Mục 3.19 là R2 |
| 4, gồm 4.7 | `specs/non-functional.md` |
| 5.1 đến 5.4 | `docs/constraints-and-risks.md` |
| 6.1, 6.2 | `specs/mini-app-package.md` |
| 6.3 | `specs/finding-codes.md` |
| 6.4 | `specs/entities/<context>.md` |
| 6.5 | `docs/third-party.md` |
| 6.6 | Trường `sheet` ở đầu file R. Các cột khác suy ra từ bảng AC |

## Nguồn gốc

[SRS docx gốc, bản 0.3](https://drive.google.com/file/d/1yQHt90OcUqCU8T5JeIK8VuOZFXzhgRdl/view)

| Ngày | Bản | Người viết | Thay đổi |
|---|---|---|---|
| 31/12/2026 | 0.1 | Thân Trịnh Minh Phúc | Bản nháp đầu tiên, viết từ đề bài, sheet công việc và báo cáo 31/12. |
| 31/12/2026 | 0.2 | Nguyễn Bùi Gia Huy | Phần A: vai trò, ma trận quyền, vòng đời 9 trạng thái, 12 use case, 161 tiêu chí, 74 yêu cầu chức năng mới. |
| 31/12/2026 | 0.3 | Không ghi trong file | Lấy phần A bản 0.2 làm gốc. Thêm ba mini-app, thông báo từ máy chủ và 31 ngoại lệ. Các mục phi chức năng, dữ liệu và đặc tả gói lấy tạm, chờ phần B. Ngày 01/01/2027 sửa 15 chỗ theo danh sách của Huy. |
| 01/01/2027 | Repo | Chuyển bằng script | Chuyển SRS 0.3 vào `specs/`, giữ nguyên câu chữ và mã. Từ đây lịch sử nằm trong git. |

Thay đổi của bản 0.3 so với hai bản 0.2:

| Phần | Thay đổi | Lý do |
|---|---|---|
| Từ v0.2 phần A | Giữ nguyên 125 yêu cầu, chỉ bổ sung ý vào 16 yêu cầu: FR-1.8, FR-1.14, FR-1.19, FR-2.7, FR-2.17, FR-3.2, FR-3.4, FR-3.5, FR-5.6, FR-5.10, FR-6.1, FR-6.2, FR-6.4, FR-6.6, FR-8.1, FR-8.3. | Lấy ý còn thiếu từ bản Word, phần rà ngoại lệ và quyết định của Huy. |
| Quyết định ngày 31/12/2026 | Sửa 15 chỗ: kho gói, thời gian kiểm, luật đặt mã, khoá tài khoản, iframe, khoá ký dự phòng, quyền database của worker, gói đợt 1, RR-20, RR-21. Thêm AC-04.12, AC-05.31. | Theo danh sách Huy gửi. Một số mã từ QD-69 trở đi chỉ có trong sổ quyết định bản mới. |
| Phạm vi | Đưa thông báo từ máy chủ và ba mini-app vào phạm vi. Nhóm chốt đổi QD-19: tắt app vẫn nhận thông báo. | Người dùng cần nhận thông báo cả khi không mở app. |
| Chốt ngày 01/01/2027 | Làm hoàn ứng trước, nghỉ phép sau. Ảnh hoá đơn lưu trên Cloudflare R2 (FR-9.23). Lộ khoá ký thì thu hồi khoá (FR-1.27). Các câu hỏi cũ được thay bằng phương án ở mục 5.2. | Để tài liệu không còn phần chờ trả lời. |
| Mã đổi so với bản Word 0.2 | FR-1.9 thành FR-2.17. FR-2.8 thành FR-2.24. FR-2.9 thành FR-2.12. UC-12 gộp vào UC-04, UC-13 vào UC-01, UC-15 thành UC-12. | Mã trùng nhau nhưng khác nghĩa. |
| Đăng nhập và nhóm | Khoá tài khoản, hết phiên, rời nhóm thì không mở và không cấp token (AC-02.24, AC-03.22). | Chặn người đã nghỉ việc hoặc đã rời nhóm. |
| Tải và chạy mini-app | FR-1.22, FR-1.23, FR-5.18 và thông báo tạm ngừng. | Tải lỗi, app bị gỡ lúc đang mở, đường ra mạng khác. |
| Thông báo | FR-2.24, FR-2.25, FR-2.26. | Máy dùng chung, bấm thông báo khi đã đăng xuất. |
| Duyệt và phát hành | FR-3.28, FR-7.18, quá hạn quét ở FR-5.10. | Gói duyệt ở đợt 1 chưa quét, công cụ quét treo, không còn ai duyệt được. |
| 13 tình huống thêm | FR-1.24 đến FR-1.26, FR-2.27, FR-2.28, FR-3.29, FR-9.14 đến FR-9.22. Đơn hoàn ứng có thêm ngày hoá đơn. | Theo cách các sản phẩm thật đang làm. Lộ khoá ký gói giữ theo SEC-3. |
| Phòng và đơn | FR-3.27, FR-9.8 đến FR-9.13. | Gửi trùng, hai người cùng xử lý, phòng thiếu quản lý, dữ liệu sai, huỷ đơn. |
| Đã có sẵn ở phần A | Hỏi trạng thái định kỳ (FR-1.9 đến FR-1.12), dùng nốt bản bị gỡ (FR-1.15), huỷ chụp (FR-2.22), trang lạ gọi bridge (AC-03.11), hai người cùng duyệt gói (FR-3.17), đăng nhập CMS (FR-3.1). | Đã kiểm, không cần thêm yêu cầu. |

Tài liệu tham khảo:

- Đề bài 3 của FPT IS: Nền tảng Super App và AI Agent kiểm duyệt mini-app.
- SRS v0.1, Thân Trịnh Minh Phúc, 31/12/2026.
- SRS v0.2 phần A, Nguyễn Bùi Gia Huy, 31/12/2026. Các mã QD và RR dẫn từ sổ quyết định của nhóm.
- Luật 91/2025/QH15, Điều 9. Dẫn theo SRS v0.2 phần A.
- Sheet công việc của nhóm, tab SuperApp, đọc ngày 31/12/2026.
- User Story v3 và Backlog v2, ngày 31/12/2026.
