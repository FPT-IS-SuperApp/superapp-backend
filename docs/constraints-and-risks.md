# Ràng buộc, giả định, pháp lý và rủi ro

## Ràng buộc

- Nguồn lực: Nhóm có 5 người. Hạn trong kế hoạch là 30/04/2027. Mùng 1 Tết là 06/02/2027, kế hoạch dự trù mất 1 đến 2 tuần.
- Mã không tin cậy: Hệ thống không chạy mã trong gói ở bất kỳ bước kiểm tra nào.
- Quyết định: Người duyệt là người quyết định cuối cùng. AI Agent chỉ đưa ra báo cáo.
- Công nghệ mini-app: Mini-app là file .zip chứa HTML, CSS và JavaScript, để các đội làm việc độc lập và ra bản mới mà không phải sửa app chủ.
- Chia đợt: Đợt 1 chưa có pipeline nên phiên bản được duyệt tay và chỉ dùng để thử. Từ đợt 2, phiên bản không có báo cáo quét tĩnh đầy đủ thì không duyệt và không phát hành được (FR-7.10, FR-3.28). Gói duyệt tay ký bằng khoá thử, app bản thật không mở được (QD-94). Trong ba mini-app, nhóm làm luồng hoàn ứng trước: gửi đơn, quản lý duyệt, kế toán xác nhận đã chi đều ở đợt 1. Nghỉ phép làm sau.

## Giả định và phụ thuộc

Tài liệu viết theo các phương án sau. Đổi phương án nào thì sửa phần ghi ở cột cuối.

| Nội dung | Phương án | Ảnh hưởng tới |
|---|---|---|
| Hệ điều hành | Chỉ làm Android. Chưa làm iOS. | UX-1, UC-03 |
| Đăng nhập | Nhóm tự dựng Keycloak, nối theo OpenID Connect. Quản trị viên của Keycloak tạo và khoá tài khoản. | UC-01, UC-11 |
| LLM | Gọi LLM bên ngoài, đã che bí mật trước khi gửi. Đổi sang LLM nội bộ bằng cấu hình. | UC-05, FR-6.1, FR-6.6 |
| Bộ mini-app cài sẵn lỗi | Nhóm tự tạo: Linh viết 16 gói, Lạc viết 8 gói giữ riêng, Kiệt kiểm chéo (QD-32). | UC-10, FR-8.1 |
| Hạn hoàn thành | 30/04/2027. | Mục 5.1 |
| Kho gói và ảnh hoá đơn | Được dùng Cloudflare R2, chia hai kho riêng (QD-101). Ảnh hoá đơn mã hoá trước khi lưu (QD-102). | FR-3.26, FR-9.23 |
| Gửi thông báo | Firebase Cloud Messaging. | FR-2.24 |
| Đổi tên, mô tả, biểu tượng mini-app | Không cho đổi sau khi đăng ký, để không giả làm dịch vụ khác. | FR-3.2 |
| Ba mini-app và máy chủ lưu đơn | Nhóm tự làm. | FR-9 |
| Máy chủ demo | Chạy trên máy của nhóm (QD-73). | Mục 5.1 |
| Kế toán và quản lý cấp trên | Mỗi nhóm có ít nhất hai người, để không ai tự xử lý đơn của mình. | FR-9.6, FR-3.27 |

> [MÂU THUẪN: MT-6. SRS coi như đã có câu trả lời về đổi tên mini-app (FR-3.2), người làm app con, và số kế toán, quản lý cấp trên. Sổ quyết định còn để mở CH-01, CH-02, CH-03.]

Các giả định phát sinh khi viết phần A là QD-44 đến QD-59 và QD-80 đến QD-93. Nội dung nằm ở [sổ quyết định](decisions.md).

Ba điểm nhóm đã chốt: thời hạn giữ và xoá dữ liệu (QD-29), quy mô và giới hạn gói (QD-35), ngưỡng đạt của R8 (QD-34).

Các con số chưa đo nên vẫn là giả định: 60 giây và 5 phút, giữ lượt mở và lỗi 90 ngày, ẩn danh tài khoản đã xoá trong 30 ngày, lệch 5 dòng, ngưỡng R8, quy mô, 5 gói và 3 lần chạy, 10 phút cho một bước quét, 10 MB cho ảnh hoá đơn, 10 giây thì coi là mini-app treo, 3 ngày làm việc thì chuyển cấp trên, 7 ngày cho đơn nghỉ nộp sau.

## Pháp lý

- Dữ liệu cá nhân: Cách hỏi và rút đồng ý ở UC-03, UC-12 viết theo Luật 91/2025/QH15, Điều 9. Nhóm chưa đọc được Nghị định 356/2025. Hệ thống còn lưu đơn nghỉ phép và ảnh hoá đơn, phần B phải định mục đích, người xem và thời hạn giữ. Ảnh hoá đơn đã mã hoá vẫn là dữ liệu cá nhân, nên demo chỉ dùng ảnh giả (QD-102).
- Dữ liệu gửi cho LLM: Đọc điều khoản về dữ liệu gửi đi trước khi chọn model.
- Kho ứng dụng: Chỉ làm Android. Sau này làm iOS thì đối chiếu từng hàm SDK với quy định 4.7 của Apple.

## Rủi ro

Bảng này là nơi duy nhất giữ rủi ro. RR-11 chỉ có trong sổ quyết định, không có trong SRS v0.3.

| Mã | Rủi ro | Đến từ | Cách giảm |
|---|---|---|---|
| RR-01 | Một người vừa duyệt vừa phát hành, một mình đưa gói tới người dùng. | QD-11 | Người đó không thuộc đội sở hữu (QD-10, QD-22). Nhật ký ghi riêng hai bước. |
| RR-02 | Mini-app bị đóng khi thu hồi, người dùng mất dữ liệu đang nhập. | QD-07 | App báo mini-app đã bị thu hồi. Tài liệu SDK khuyên mini-app tự lưu nháp. |
| RR-03 | Bản lỗi tới mọi nhóm được cấp cho tới khi bị thu hồi. | QD-06 | Thu hồi có hiệu lực trong 65 giây khi có mạng và API chạy bình thường. Thử trước bằng mini-app mã riêng. |
| RR-04 | Máy mất mạng vẫn chạy bản đã thu hồi khoảng 5 phút. | QD-08 | Hết 5 phút thì đóng, không mở lại được khi chưa có mạng. |
| RR-05 | Người duyệt cẩu thả bấm "báo nhầm" cho qua. | QD-13, QD-14 | Bắt buộc lý do cho từng phát hiện, lưu tên và thời điểm. |
| RR-06 | Người duyệt xác nhận đã đọc file AI bỏ sót nhưng thực tế không đọc. | QD-15 | Liệt kê từng file, lưu lời xác nhận. Không có cách kiểm chắc chắn. |
| RR-07 | Nhóm người dùng tạo tay nên lệch với nhân sự thật. | QD-18 | Khoá tài khoản ở hệ thống đăng nhập là mất quyền vào app. |
| RR-08 | Người làm AI cũng viết mẫu, AI giỏi đúng loại lỗi họ nghĩ ra. | QD-31 | Phần giữ riêng do người ngoài nhóm làm AI viết (QD-32). |
| RR-09 | 20 lỗi giữ riêng là ít, mỗi lỗi bằng 5 điểm phần trăm. | QD-33 | Báo cáo ghi số lỗi thật cạnh tỷ lệ, đo ít nhất ba lần (FR-8.4). |
| RR-10 | Số liệu tải chỉ đúng với quy mô demo. | QD-35 | Ghi rõ điều kiện đo cạnh mỗi ngưỡng. |
| RR-11 | Mentor trả lời M1 đến M5 muộn, SRS không kịp duyệt ngày 13/01/2027. | QD-36 | Không còn: năm câu đã dùng phương án ở SRS mục 5.2 (QD-99). Còn chờ ai trả phí LLM (CH-09) và ngày bảo vệ (CH-10). |
| RR-12 | API ngừng quá 5 phút thì mọi mini-app đang mở đều bị đóng. | QD-08 | Tách rõ thông báo "mất kết nối" với "bị thu hồi". Đặt ngưỡng sẵn sàng của API ở phần B. |
| RR-13 | Tắt quyền không lấy lại được dữ liệu mini-app đã nhận trước đó. | QD-26 | Trang quyền ghi rõ điều này. Người duyệt xem domain nhận dữ liệu. |
| RR-14 | Câu lệnh giấu trong mã vẫn có thể đánh lừa AI. | QD-40 | Kết quả quét tĩnh không qua AI. Người duyệt quyết định cuối. |
| RR-15 | Quản trị viên cấp vai trò người duyệt cho người thông đồng. Chỉ quản trị viên xem được nhật ký nên khó lộ. | QD-12 | Nhật ký không sửa, không xoá được. Bàn thêm ở vòng grill sau khi viết. |
| RR-16 | Một quản trị viên thu hồi hàng loạt mini-app, không đảo ngược được. | QD-03 | Nhật ký có tên và lý do. Đội phát triển nộp lại phiên bản mới. |
| RR-17 | Mã xấu nằm sẵn trong gói và chỉ chạy khi máy chủ của đội phát triển bật cờ. | QD-59 | AI và người duyệt đọc mã. Thu hồi khi phát hiện. Không có cách chặn chắc chắn. |
| RR-18 | Ba mini-app, máy chủ lưu đơn và thông báo từ máy chủ chưa có việc trong kế hoạch nên có thể trễ hạn. | FR-9, FR-2.24 | Đợt 1 chỉ làm luồng hoàn ứng. Nghỉ phép và thông báo từ máy chủ xếp vào đợt 3. |
| RR-19 | Chặn kết nối trong WebView có thể không bắt được mọi đường ra mạng. | FR-1.23 | Dựng thử sớm với chuyển hướng, WebSocket và WebRTC. Pipeline báo mã dùng WebRTC (FR-5.18). |
| RR-20 | Chiếm được API thì ký được gói độc. | SEC-3 | Thu hồi khoá đang dùng (FR-1.27). Khoá dự phòng không để trên máy chủ API. |
| RR-21 | Một người giữ cả tài khoản R2 và khoá dự phòng. | SEC-3 | Giao tài khoản R2 và khoá dự phòng cho hai người khác nhau: Phúc giữ tài khoản R2, Huy và Kiệt giữ khoá dự phòng (QD-103). |
