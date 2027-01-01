---
id: UC-04
context: catalog
requirements: [R3, R5]
stories: [S20, S21, S22, S47, S63, S72]
repos: [backend, web]
---

# UC-04 Nộp gói

**Actor:** Đội phát triển

## Điều kiện trước

- Người nộp là thành viên của một đội phát triển.

## Luồng chính

1. Người nộp đăng ký mini-app với mã, tên, mô tả, biểu tượng. Mini-app thuộc đội của họ.
2. Người nộp nhập số phiên bản và tải gói .zip lên.
3. Hệ thống kiểm dung lượng, số phiên bản và luật một bản chờ.
4. Hệ thống lưu gói, tạo phiên bản ở "Đang kiểm tra" và trả lời "đã nhận gói".
5. Người nộp theo dõi trạng thái, xem báo cáo và quyết định trên CMS.

## Luồng thay thế

- **A1.** Mini-app đã đăng ký: bắt đầu từ bước 2.
- **A2.** Rút phiên bản: khi phiên bản ở "Đang kiểm tra", "Kiểm tra lỗi" hoặc "Chờ duyệt", thành viên đội rút được. Phiên bản sang "Đã rút", pipeline đang chạy thì dừng.
- **A3.** Bị từ chối hoặc không hợp lệ: đội sửa rồi nộp phiên bản mới, số chưa dùng và lớn hơn mọi bản từng được duyệt.
- **A4.** Khoá gửi thông báo: thành viên đội tạo, đổi hoặc thu hồi khoá của mini-app. CMS chỉ hiện khoá một lần lúc tạo. Quản trị viên cũng thu hồi được khoá.

## Luồng lỗi

- **E1.** Trùng mã mini-app hoặc mã sai luật đặt ở FR-3.2: không đăng ký được, báo đúng lý do.
- **E2.** Gói quá 20 MB: từ chối ngay, không tạo phiên bản.
- **E3.** Số phiên bản sai dạng, đã dùng, hoặc không lớn hơn mọi bản từng được duyệt: từ chối ngay, báo rõ lý do nào trong ba lý do và số lớn nhất từng được duyệt.
- **E4.** Mini-app đang có một bản chờ: từ chối ngay, báo số của bản đó.
- **E5.** Người nộp không thuộc đội sở hữu: từ chối.
- **E6.** Kho gói không nhận file: báo lỗi, không tạo phiên bản, số phiên bản chưa bị tính là đã dùng.

## Kết quả

Có một phiên bản mới ở "Đang kiểm tra" và một việc trong hàng đợi. Nội dung gói không đổi được nữa.

## Log

- Người tải hoặc người rút
- Thời điểm
- Mini-app, số phiên bản, mã băm và kích thước

## Tiêu chí nghiệm thu

| Mã | Given | When | Then | Yêu cầu |
|---|---|---|---|---|
| AC-04.1 | Đã có mini-app mã vn.fpt.demo.leave | Đội khác đăng ký cùng mã | Bị từ chối, báo mã đã có | FR-3.2 |
| AC-04.2 | Bình thuộc đội Alpha, mini-app X thuộc đội Beta | Bình tải gói cho X, qua CMS và gọi thẳng API | Cả hai bị từ chối | FR-3.3 |
| AC-04.3 | X có 1.9.0 từng được duyệt và 9.9.9 không hợp lệ | Tải gói với số 9.9.9, 1.8.0, "1.10", rồi 1.10.0 | Ba số đầu bị từ chối. 1.10.0 được nhận | FR-3.3, FR-3.19 |
| AC-04.4 | X 1.2.0 đang "Chờ duyệt" | Tải gói 1.3.0 | Bị từ chối, báo 1.2.0 đang chờ. Rút 1.2.0 rồi tải lại 1.3.0 thì được nhận | FR-3.12, FR-3.13 |
| AC-04.5 | Gói hợp lệ 5 MB, pipeline đang dừng | Tải lên, rồi bật lại pipeline | Người nộp nhận "đã nhận gói" khi pipeline còn dừng, phiên bản ở "Đang kiểm tra". Bật lại thì pipeline tự chạy | FR-5.1 |
| AC-04.6 | Gói 21 MB | Tải lên | Bị từ chối, danh sách phiên bản không đổi | FR-5.2 |
| AC-04.7 | X 1.2.0 đang "Đã duyệt" | Thành viên đội bấm rút | Bị từ chối, trạng thái không đổi | FR-3.13 |
| AC-04.8 | X 1.2.0 bị từ chối | Thành viên đội mở phiên bản đó | Thấy quyết định, lý do, báo cáo và gợi ý khắc phục | FR-7.6 |
| AC-04.9 | X 1.2.0 đang "Đang kiểm tra", pipeline đang chạy bước AI | Thành viên đội rút, chờ quá 15 phút | Phiên bản vẫn ở "Đã rút", không có báo cáo mới | FR-3.13 |
| AC-04.10 | X 1.2.0 ở "Kiểm tra lỗi" | Thành viên đội rút | Phiên bản sang "Đã rút", đội nộp được bản mới | FR-3.13 |
| AC-04.11 | Kho gói đang hỏng | Tải gói 1.3.0, sửa kho gói, tải lại 1.3.0 | Lần đầu báo lỗi, danh sách phiên bản không đổi. Lần hai được nhận | FR-3.26 |
| AC-04.12 | Sáu mã: 1vn.fpt, vn..fpt, vn.fpt., vn-fpt, VN.fpt và một mã dài 64 ký tự | Thành viên đội đăng ký mini-app với từng mã | Cả sáu bị từ chối | FR-3.2 |
| AC-04.13 | X thuộc đội Alpha. Bình thuộc đội Alpha, Nga thuộc đội Beta, Dung là quản trị viên | Bình tạo khoá rồi mở lại trang, Nga đổi khoá của X, Dung thu hồi khoá | Khoá chỉ hiện một lần. Nga bị từ chối. Dung thu hồi được. Nhật ký có dòng của Bình và Dung | FR-3.29 |
| AC-04.14 | X đã đăng ký | Thành viên đội sở hữu gọi API đổi tên của X | Bị từ chối, tên không đổi | FR-3.2 |

> [MÂU THUẪN: MT-1. SRS coi Cloudflare R2 là kho gói đã chốt. QD-63 và QD-69 còn chờ mentor trả lời CH-04, nhánh kia là thư mục trên ổ đĩa máy chủ.]

> [MÂU THUẪN: MT-6. SRS coi như đã có câu trả lời về đổi tên mini-app (FR-3.2), người làm app con, và số kế toán, quản lý cấp trên. Sổ quyết định còn để mở CH-01, CH-02, CH-03.]
