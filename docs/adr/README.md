# Quyết định kiến trúc (ADR)

ADR-1 đến ADR-13 chép từ kiến trúc v0.2 mục 9.1. ADR mới bắt đầu từ 14, mỗi ADR một file `ADR-14-<tên>.md`, viết từ [mẫu ADR](../_templates/adr.md), rồi thêm một dòng vào bảng này.

"Đã chốt" nghĩa là Huy đã đồng ý trong [sổ quyết định](../decisions.md), mentor chưa duyệt. Mã ADR-1 đến ADR-10 là KT-1 đến KT-10 của kiến trúc bản 0.1.

| Mã | Quyết định | Lý do | Phương án đã bỏ | Trạng thái |
|---|---|---|---|---|
| ADR-1 | Backend là modular monolith, chỉ tách phần kiểm gói | Một lần triển khai, một database, dễ gỡ lỗi với 5 người. | Microservices: thêm lỗi mạng, nhiều bản triển khai và khó giữ dữ liệu khớp nhau. | Đã chốt, QD-65 |
| ADR-2 | Mỗi module chia bốn lớp, riêng usage làm gọn | Test luật duyệt và phát hành không cần database. Đổi LLM hay kho gói chỉ sửa lớp ngoài. | Gọi database thẳng từ đường dẫn API: nhanh lúc đầu, nhưng luật nghiệp vụ nằm rải rác. | Đã chốt, QD-65 |
| ADR-3 | PostgreSQL làm luôn hàng đợi | Phiên bản và việc cần kiểm ghi chung một giao dịch. Không phải chạy thêm phần mềm. | Redis, RabbitMQ: thêm một dịch vụ, và phải tự xử lý khi database ghi được mà hàng đợi thì không. | Đã chốt, QD-65 |
| ADR-4 | Python và FastAPI, openapi.yaml viết tay trước | API và worker dùng chung một bộ mã Python. Đường dẫn gọi database viết bằng def thường. | NestJS: cùng ngôn ngữ với CMS, nhưng backend sẽ dùng hai ngôn ngữ. | Đã chốt, QD-66 |
| ADR-5 | Flutter và flutter_inappwebview 6.1.5 sau một interface | Chặn được request và biết lời gọi đến từ trang nào. | webview_flutter : không làm được hai việc đó. Viết Kotlin ngay từ đầu: tốn công hơn, giữ làm phương án dự phòng. | Đã chốt, QD-60, chưa dựng thử |
| ADR-6 | React và TypeScript cho CMS | Cùng ngôn ngữ với SDK và mini-app. | Trang do máy chủ dựng: ít code hơn, nhưng khó làm màn hình xem mã và báo cáo. | Đã chốt, QD-65 |
| ADR-7 | Keycloak cho đăng nhập | Theo chuẩn OpenID Connect. Sau này nối được tài khoản công ty. | Tự viết đăng nhập: tốn công và dễ sai về bảo mật. | Chờ M2 |
| ADR-8 | Kho gói theo chuẩn S3, sau một interface | Đổi được nhà cung cấp mà không sửa luật nghiệp vụ. | Lưu file trong PostgreSQL: làm bản sao lưu database lớn lên. | Chưa chốt SeaweedFS hay R2, xem mục 9.2 |
| ADR-9 | App tải gói qua API, không tải thẳng từ kho gói | API kiểm nhóm người dùng ở mỗi lần tải (FR-3.7). | Link tạm của S3: giảm tải cho API, nhưng ai có link đều tải được tới khi link hết hạn. | Đã chốt, QD-65 |
| ADR-10 | Vai trò và nhóm lưu trong database của nhóm | Đổi hệ thống đăng nhập mà không mất phân quyền. Đổi vai trò có tác dụng ngay. | Vai trò trong token của Keycloak: ít bảng hơn, nhưng đổi vai trò phải chờ token mới. | Đã chốt, QD-65 |
| ADR-11 | Tách scanner không có mạng khỏi worker | Gói khai thác được lỗi giải nén thì không lấy được mật khẩu và key. | Một worker làm hết: ít container hơn, nhưng lỗi ở bước giải nén lộ mọi bí mật của worker. | Đã chốt, QD-61 |
| ADR-12 | Token danh tính riêng cho mỗi mini-app, hạn 5 phút | Backend của mini-app biết người dùng là ai mà không cầm token của app chủ. | Đưa token app chủ cho mini-app: mini-app gọi được API thay người dùng. | Đã chốt, QD-62 |
| ADR-13 | Mỗi mini-app một tên miền ảo, đổi dấu chấm thành gạch ngang | Cookie và dữ liệu web của các mini-app tách nhau. | `*.miniapp.local`, hoặc giữ dấu chấm trong mã: mini-app đọc được cookie của nhau. | QD-68 đã chốt, phần gạch ngang là đề xuất |

Xem lại ADR-1 khi một module cần chạy trên nhiều máy hơn hẳn phần còn lại, hoặc khi có đội riêng phụ trách module đó.

"Mục 9.2" ở dòng ADR-8 là mục của [kiến trúc v0.2](https://drive.google.com/file/d/1a5V0aqzvZoPTm8sOQi6EBck-lH8EbTM4/view).

Sổ quyết định đã đi trước bảng này ở ba dòng:

> [MÂU THUẪN: MT-9. ADR-8 còn để ngỏ SeaweedFS hay R2. QD-63 và QD-69 đã bỏ SeaweedFS.]

> [MÂU THUẪN: MT-14. Kiến trúc v0.2 (ADR-7, mục 10.1) để Keycloak chờ M2 và bỏ container này nếu công ty có SSO. QD-75 đã chốt giữ Keycloak ở cả hai nhánh.]

> [MÂU THUẪN: MT-19. ADR-13 ghi phần gạch ngang là đề xuất. QD-68 đã chốt phần đó.]
