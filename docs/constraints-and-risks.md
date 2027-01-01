# Ràng buộc, giả định, pháp lý và rủi ro

## Ràng buộc

- Nguồn lực: Nhóm có 5 người. Hạn trong kế hoạch là 30/04/2027. Mùng 1 Tết là 06/02/2027, kế hoạch dự trù mất 1 đến 2 tuần.
- Mã không tin cậy: Hệ thống không chạy mã trong gói ở bất kỳ bước kiểm tra nào.
- Quyết định: Người duyệt là người quyết định cuối cùng. AI Agent chỉ đưa ra báo cáo.
- Công nghệ mini-app: Mini-app là file .zip chứa HTML, CSS và JavaScript, để các đội làm việc độc lập và ra bản mới mà không phải sửa app chủ.
- Chia đợt: Đợt 1 chưa có pipeline nên phiên bản được duyệt tay và chỉ dùng để thử. Từ đợt 2, phiên bản không có báo cáo quét tĩnh đầy đủ thì không duyệt và không phát hành được (FR-7.10, FR-3.28). Gói duyệt tay ký bằng khoá thử, app bản thật không mở được (QD-94). Trong ba mini-app, nhóm làm luồng hoàn ứng trước: gửi đơn, quản lý duyệt, kế toán xác nhận đã chi đều ở đợt 1. Nghỉ phép làm sau.

> [MÂU THUẪN: MT-4. SRS xếp cả gửi, duyệt và xác nhận chi vào đợt 1. QD-79 chỉ làm gửi và theo dõi đơn trước 31/03/2027.]

## Giả định và phụ thuộc

Tài liệu viết theo các phương án sau. Đổi phương án nào thì sửa phần ghi ở cột cuối.

| Nội dung | Phương án | Ảnh hưởng tới |
|---|---|---|
| Hệ điều hành | Chỉ làm Android. Chưa làm iOS. | UX-1, UC-03 |
| Đăng nhập | Nhóm tự dựng Keycloak, nối theo OpenID Connect. Quản trị viên của Keycloak tạo và khoá tài khoản. | UC-01, UC-11 |
| LLM | Gọi LLM bên ngoài, đã che bí mật trước khi gửi. Đổi sang LLM nội bộ bằng cấu hình. | UC-05, FR-6.1, FR-6.6 |
| Bộ mini-app cài sẵn lỗi | Nhóm tự tạo: Linh viết 16 gói, Lạc viết 8 gói giữ riêng, Kiệt kiểm chéo (QD-32). | UC-10, FR-8.1 |
| Hạn hoàn thành | 30/04/2027. | Mục 5.1 |
| Kho gói và ảnh hoá đơn | Được dùng Cloudflare R2, chia hai kho riêng. | FR-3.26, FR-9.23 |
| Gửi thông báo | Firebase Cloud Messaging. | FR-2.24 |
| Đổi tên, mô tả, biểu tượng mini-app | Không cho đổi sau khi đăng ký, để không giả làm dịch vụ khác. | FR-3.2 |
| Ba mini-app và máy chủ lưu đơn | Nhóm tự làm. | FR-9 |
| Máy chủ demo | Chạy trên máy của nhóm (QD-73). | Mục 5.1 |
| Kế toán và quản lý cấp trên | Mỗi nhóm có ít nhất hai người, để không ai tự xử lý đơn của mình. | FR-9.6, FR-3.27 |

> [MÂU THUẪN: MT-1. SRS coi Cloudflare R2 là kho gói đã chốt. QD-63 và QD-69 còn chờ mentor trả lời CH-04, nhánh kia là thư mục trên ổ đĩa máy chủ.]

> [MÂU THUẪN: MT-2. SRS lưu ảnh hoá đơn trên Cloudflare R2. QD-98 (đề xuất) giữ ảnh trên máy chủ lưu đơn, không đưa lên dịch vụ nước ngoài.]

> [MÂU THUẪN: MT-3. SRS gửi thông báo từ máy chủ qua Firebase. QD-19 chỉ cho hiện thông báo trên máy. SRS mục 6.7 nói nhóm đã đổi QD-19, sổ chưa ghi.]

> [MÂU THUẪN: MT-5. SRS ghi năm điểm này là phương án đã chọn: Android, Keycloak, LLM bên ngoài, bộ mẫu tự làm, hạn 30/04/2027. QD-36 và QD-01 nói M1 đến M5 còn chờ mentor và không có mặc định. Riêng việc giữ Keycloak đã chốt ở QD-75, M2 chỉ còn hỏi có nối SSO công ty không.]

> [MÂU THUẪN: MT-6. SRS coi như đã có câu trả lời về đổi tên mini-app (FR-3.2), người làm app con, và số kế toán, quản lý cấp trên. Sổ quyết định còn để mở CH-01, CH-02, CH-03.]

Các giả định phát sinh khi viết phần A là QD-44 đến QD-59 và QD-80 đến QD-93. Nội dung nằm ở [sổ quyết định](decisions.md).

Ba điểm nhóm đã chốt: thời hạn giữ và xoá dữ liệu (QD-29), quy mô và giới hạn gói (QD-35), ngưỡng đạt của R8 (QD-34).

Các con số chưa đo nên vẫn là giả định: 60 giây và 5 phút, giữ lượt mở và lỗi 90 ngày, ẩn danh tài khoản đã xoá trong 30 ngày, lệch 5 dòng, ngưỡng R8, quy mô, 5 gói và 3 lần chạy, 10 phút cho một bước quét, 10 MB cho ảnh hoá đơn, 10 giây thì coi là mini-app treo, 3 ngày làm việc thì chuyển cấp trên, 7 ngày cho đơn nghỉ nộp sau.

## Pháp lý

- Dữ liệu cá nhân: Cách hỏi và rút đồng ý ở UC-03, UC-12 viết theo Luật 91/2025/QH15, Điều 9. Nhóm chưa đọc được Nghị định 356/2025. Hệ thống còn lưu đơn nghỉ phép và ảnh hoá đơn, phần B phải định mục đích, người xem và thời hạn giữ.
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
| RR-11 | Mentor trả lời M1 đến M5 muộn, SRS không kịp duyệt ngày 13/01/2027. | QD-36 | Hỏi trong buổi 31/12/2026, nhắc lại ở buổi 06/01/2027. |
| RR-12 | API ngừng quá 5 phút thì mọi mini-app đang mở đều bị đóng. | QD-08 | Tách rõ thông báo "mất kết nối" với "bị thu hồi". Đặt ngưỡng sẵn sàng của API ở phần B. |
| RR-13 | Tắt quyền không lấy lại được dữ liệu mini-app đã nhận trước đó. | QD-26 | Trang quyền ghi rõ điều này. Người duyệt xem domain nhận dữ liệu. |
| RR-14 | Câu lệnh giấu trong mã vẫn có thể đánh lừa AI. | QD-40 | Kết quả quét tĩnh không qua AI. Người duyệt quyết định cuối. |
| RR-15 | Quản trị viên cấp vai trò người duyệt cho người thông đồng. Chỉ quản trị viên xem được nhật ký nên khó lộ. | QD-12 | Nhật ký không sửa, không xoá được. Bàn thêm ở vòng grill sau khi viết. |
| RR-16 | Một quản trị viên thu hồi hàng loạt mini-app, không đảo ngược được. | QD-03 | Nhật ký có tên và lý do. Đội phát triển nộp lại phiên bản mới. |
| RR-17 | Mã xấu nằm sẵn trong gói và chỉ chạy khi máy chủ của đội phát triển bật cờ. | QD-59 | AI và người duyệt đọc mã. Thu hồi khi phát hiện. Không có cách chặn chắc chắn. |
| RR-18 | Ba mini-app, máy chủ lưu đơn và thông báo từ máy chủ chưa có việc trong kế hoạch nên có thể trễ hạn. | FR-9, FR-2.24 | Đợt 1 chỉ làm luồng hoàn ứng. Nghỉ phép và thông báo từ máy chủ xếp vào đợt 3. |
| RR-19 | Chặn kết nối trong WebView có thể không bắt được mọi đường ra mạng. | FR-1.23 | Dựng thử sớm với chuyển hướng, WebSocket và WebRTC. Pipeline báo mã dùng WebRTC (FR-5.18). |
| RR-20 | Chiếm được API thì ký được gói độc. | SEC-3 | Thu hồi khoá đang dùng (FR-1.27). Khoá dự phòng không để trên máy chủ API. |
| RR-21 | Một người giữ cả tài khoản R2 và khoá dự phòng. | SEC-3 | Giao tài khoản R2 và khoá dự phòng cho hai người khác nhau. |

Sổ quyết định ghi năm dòng khác với SRS. Giữ nguyên cả hai bản cho tới khi có người chốt:

| Mã | Rủi ro | Đến từ | Cách giảm |
|---|---|---|---|
| RR-07 | Nhóm người dùng tạo tay nên lệch với nhân sự thật. | QD-18 | Khoá tài khoản ở hệ thống đăng nhập là mất quyền vào app. `[CHỜ M2]` |
| RR-18 | Ba mini-app và máy chủ lưu đơn chưa có việc trong kế hoạch nên có thể trễ hạn. | FR-9 | Chép từ SRS v0.3: xếp phần lớn vào đợt 3. |
| RR-19 | Chặn kết nối trong WebView có thể không bắt được mọi đường ra mạng. | FR-1.23 | Chép từ SRS v0.3: dựng thử sớm với chuyển hướng, WebSocket và WebRTC. |
| RR-20 | Kẻ tấn công chiếm được API thì ký được gói độc. | QD-72 | Khoá dự phòng cất ngoài máy chủ. Chữ ký chỉ chặn gói bị sửa ở R2 và trên đường tải. |
| RR-21 | Phúc vừa đứng tên tài khoản R2 vừa giữ khoá ký dự phòng. Một người có cả hai thì tự thay được gói và ký lại. | QD-70, QD-72 | Bucket lock giữ gói cũ, tài khoản có người quản trị thứ hai. Phần còn lại phải chấp nhận. |

> [MÂU THUẪN: MT-16. Cách giảm RR-07, RR-18, RR-19, RR-20 ở SRS và ở sổ quyết định ghi khác nhau.]

> [MÂU THUẪN: MT-7. RR-21 trong SRS giao tài khoản R2 và khoá dự phòng cho hai người khác nhau. QD-70 và QD-72 để Phúc giữ cả hai.]

> [MÂU THUẪN: MT-11. SRS thu hồi khoá ký bị lộ bằng lệnh gửi tới app (FR-1.27, SEC-3, RR-20). QD-72 chỉ bỏ khoá cũ khi ra bản app mới, và chấp nhận app chưa cập nhật còn tin khoá đã lộ.]
