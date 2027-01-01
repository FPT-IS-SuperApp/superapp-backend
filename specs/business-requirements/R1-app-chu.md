---
id: R1
sheet: [YC-05, YC-07, MB-01, MB-02, MB-03, MB-04, BE-01]
---

# R1. App chủ

## Vấn đề

*Đề xuất, chưa duyệt.*

Nhân viên phải dùng nhiều dịch vụ rời nhau. Doanh nghiệp cần một ứng dụng chứa mọi dịch vụ, mà vẫn dừng được ngay một dịch vụ có lỗi.

## Người hưởng lợi

*Đề xuất, chưa duyệt.*

- Người dùng: đăng nhập một lần, chỉ thấy mini-app của nhóm mình.
- Quản trị viên: thu hồi một bản thì bản đó đóng cả trên máy đang mở.

## Kết quả đo được

*Đề xuất, chưa duyệt.*

- Mở mini-app nhanh theo PERF-2 và PERF-3.
- Bản đã thu hồi đóng đúng hạn ở AC-02.3 và AC-02.4.
- Mini-app này không đọc được dữ liệu của mini-app kia (AC-02.8).

## Phạm vi

*Đề xuất, chưa duyệt.*

- **Gồm:** đăng nhập, danh sách, tải và chạy mini-app, hỏi trạng thái, cô lập mini-app.
- **Không gồm:** iOS và mini-app viết bằng mã native.

## Yêu cầu chức năng

| Mã | Yêu cầu | Tiêu chí nghiệm thu | Nguồn |
|---|---|---|---|
| FR-1.1 | Người dùng đăng nhập một lần cho app chủ và mọi mini-app. | Đăng nhập xong, mở hai mini-app khác nhau mà không phải đăng nhập lại.<br>AC-01.1, AC-01.5 | Đề bài |
| FR-1.2 | Người dùng đăng xuất được. | Sau khi đăng xuất, phiên cũ bị huỷ trên máy chủ và không mở được mini-app nào.<br>AC-01.3 | Đề xuất |
| FR-1.3 | App hiện danh sách mini-app đã phát hành cho nhóm của người dùng. | Danh sách lấy từ API, chạy trên máy thật. Người ngoài nhóm không thấy mini-app.<br>AC-01.2, AC-02.24, AC-07.7, AC-17.8 | Kế hoạch |
| FR-1.4 | App tải gói và kiểm chữ ký trước khi chạy. | Sửa một byte trong gói thì app từ chối mở.<br>AC-02.1, AC-02.12 | Kế hoạch |
| FR-1.5 | Mỗi mini-app chạy trong một WebView có vùng dữ liệu riêng. | Mini-app A không đọc được dữ liệu mà mini-app B đã lưu.<br>AC-02.8 | Đề xuất |
| FR-1.6 | App nhận phiên bản mới khi người dùng mở mini-app. | Phát hành bản mới, lần mở tiếp theo chạy bản mới.<br>AC-02.2, AC-02.7 | Kế hoạch |
| FR-1.7 | App không mở phiên bản đã thu hồi. | Thu hồi xong, lần mở tiếp theo bị từ chối và gói bị xoá khỏi máy.<br>AC-02.3, AC-02.13 | Kế hoạch |
| FR-1.8 | App báo lý do khi không mở được mini-app. | Mất mạng, gói sai chữ ký và mini-app bị thu hồi có ba thông báo khác nhau. Phiên bản đã gỡ phát hành mà người dùng bấm từ danh sách cũ thì app báo tạm ngừng.<br>AC-02.1, AC-02.6, AC-02.13, AC-08.8 | Đề xuất |
| FR-1.9 | Trong lúc một mini-app ở nền trước, app chủ phải hỏi máy chủ trạng thái phiên bản đang chạy mỗi 60 giây, tính từ lúc gửi lần hỏi trước, và chờ mỗi lần tối đa 5 giây. | AC-02.3 | QD-08 |
| FR-1.10 | Khi lần hỏi trạng thái cho biết phiên bản đang chạy đã bị thu hồi, app chủ phải đóng mini-app và báo "Mini-app đã bị thu hồi". | AC-02.3 | QD-07 |
| FR-1.11 | Trong lúc mini-app ở nền trước, nếu đã quá 5 phút từ lần hỏi trạng thái thành công cuối và không đang hỏi lại theo FR-1.12, thì app chủ phải đóng mini-app và báo mất kết nối. | AC-02.4, AC-02.15 | QD-08 |
| FR-1.12 | Khi một mini-app đang mở trở lại nền trước, app chủ phải chặn thao tác và hỏi trạng thái trong tối đa 5 giây. Hỏi được thì làm theo kết quả, không hỏi được thì mở lại thao tác và áp dụng FR-1.11. | AC-02.5, AC-02.14, AC-02.15 | QD-46 |
| FR-1.13 | Nếu không hỏi được máy chủ lúc người dùng mở mini-app, thì app chủ phải không mở và báo không có kết nối. | AC-02.6, AC-02.22 | QD-09 |
| FR-1.14 | Khi lần hỏi trạng thái cho biết người dùng không còn thuộc nhóm nào của phiên bản đang chạy, bị khoá, hoặc phiên đăng nhập hết hiệu lực, app chủ phải đóng mini-app và báo không còn quyền mở. | Tài khoản bị khoá thì mini-app đóng trong 65 giây khi hệ thống đăng nhập trả lời được. Không trả lời thì tính theo hạn của token.<br>AC-02.9, AC-02.17 | QD-45, QD-95 |
| FR-1.15 | Khi lần hỏi trạng thái cho biết phiên bản đang chạy đã bị thay thế hoặc gỡ phát hành, và không thuộc FR-1.10 hay FR-1.14, app chủ phải để mini-app chạy tiếp tới khi người dùng đóng. | AC-02.7, AC-02.16, AC-08.3 | QD-07, QD-45 |
| FR-1.16 | Nếu app chủ cũ hơn minHostVersion của phiên bản, thì app chủ phải không mở mini-app và nhắc người dùng cập nhật. | AC-02.11 | v0.1 mục 6.1 |
| FR-1.17 | Khi người dùng đăng xuất, hoặc khi tài khoản đăng nhập khác với tài khoản trước đó trên máy, app chủ phải xoá dữ liệu web của mọi mini-app. | AC-01.6, AC-01.7 | QD-81 |
| FR-1.18 | Trong lúc một mini-app đang mở, app chủ phải luôn hiện tên mini-app và nút đóng ở vùng mini-app không vẽ được. | AC-02.18, AC-02.21 | QD-85 |
| FR-1.19 | App chủ phải chỉ chạy mã trong file đuôi .html, .js, .mjs của gói, và chặn mọi mã nạp từ ngoài hoặc tạo từ chuỗi. App chủ phải chặn hẳn iframe trang ngoài, kể cả domain đã khai. | AC-02.19, AC-02.23 | QD-59, QD-77 |
| FR-1.20 | Khi app chủ xuống nền, app chủ phải dừng mã và kết nối mạng của mini-app cho tới khi xong FR-1.12. | AC-02.20 | QD-92 |
| FR-1.21 | App chủ phải chỉ hiện tên và biểu tượng mini-app lưu trong CMS. | AC-02.21 | QD-84 |
| FR-1.22 | Nếu gói tải dở dang, máy hết dung lượng hoặc máy chủ trả lỗi, thì app chủ phải xoá phần đã tải, không chạy gói, báo đúng nguyên nhân và cho thử lại. | AC-02.25 | Rà ngoại lệ |
| FR-1.23 | App chủ phải chặn mọi kết nối của mini-app tới domain không có trong phiên bản đã duyệt, gồm gọi API, ảnh, chuyển hướng và WebSocket. | AC-02.26 | Rà ngoại lệ, SEC-5 |
| FR-1.24 | Nếu mini-app treo hoặc sập, thì app chủ phải chỉ đóng mini-app đó, báo lỗi, cho người dùng bấm "Thử lại" và ghi một lỗi như FR-4.2. | Treo là không phản hồi thao tác trong 10 giây (con số đề xuất). App chủ vẫn chạy và không tự mở lại mini-app.<br>AC-02.27 | Tham khảo sản phẩm thật: Android |
| FR-1.25 | Khi người dùng đăng xuất lúc không có mạng, app chủ phải xoá phiên trên máy ngay, về màn hình đăng nhập, và gửi yêu cầu huỷ phiên tới máy chủ khi có mạng lại. | AC-01.8 | Tham khảo sản phẩm thật: Okta |
| FR-1.26 | Khi đã tải và kiểm xong gói của phiên bản mới, app chủ phải xoá gói cũ của mini-app đó khỏi máy. | Gói mới tải lỗi thì chưa xoá gói cũ. Gói cũ đang mở thì xoá sau khi đóng.<br>AC-02.28 | Tham khảo sản phẩm thật: Alipay |
| FR-1.27 | Khi nhận lệnh thu hồi một khoá ký, app chủ phải ngừng nhận mọi gói ký bằng khoá đó, đóng mini-app đang chạy bằng gói đó và xoá gói khỏi máy. | App nhận lệnh trong lần hỏi trạng thái (FR-1.9) và lúc mở mini-app, rồi nhớ lâu dài. App chỉ nhận lệnh được ký bằng khoá dự phòng.<br>AC-02.29 | Nhóm chốt 01/01/2027, SEC-3 |

> [MÂU THUẪN: MT-5. SRS ghi năm điểm này là phương án đã chọn: Android, Keycloak, LLM bên ngoài, bộ mẫu tự làm, hạn 30/04/2027. QD-36 và QD-01 nói M1 đến M5 còn chờ mentor và không có mặc định. Riêng việc giữ Keycloak đã chốt ở QD-75, M2 chỉ còn hỏi có nối SSO công ty không.]

> [MÂU THUẪN: MT-11. SRS thu hồi khoá ký bị lộ bằng lệnh gửi tới app (FR-1.27, SEC-3, RR-20). QD-72 chỉ bỏ khoá cũ khi ra bản app mới, và chấp nhận app chưa cập nhật còn tin khoá đã lộ.]
