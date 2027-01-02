# Từ dùng chung

Tên trong code, trên màn hình và trong tài liệu lấy từ bảng này. Thêm từ mới thì thêm một dòng ở đây trước.

Mọi tài liệu và code dùng đúng các tên này:

| Keyword | Tên trong code | Description |
|---|---|---|
| App chủ | host_app | Ứng dụng mobile mà người dùng cài. App chủ tải và chạy các mini-app. |
| CMS | cms | Trang web để đăng ký, duyệt, phát hành và theo dõi mini-app. |
| JS bridge | bridge | Kênh duy nhất để mini-app gọi tính năng của app chủ. |
| SDK | sdk | Thư viện JavaScript bọc JS bridge, dành cho đội phát triển. |
| Quyền | permission | Phép dùng một tính năng của app chủ, ví dụ camera. |
| Pipeline | pipeline | Chuỗi bước tự động chạy khi có gói mới, từ giải nén tới báo cáo. |
| Nền trước | foreground | Mini-app đang hiện trên màn hình và nhận thao tác. |
| Mini-app | mini_app | Một dịch vụ viết bằng công nghệ web, chạy trong app chủ. |
| Phiên bản mini-app | mini_app_version | Một lần tải gói lên CMS. Nội dung không đổi sau khi tải lên. |
| Gói | package | File .zip của một phiên bản. |
| Đội phát triển | dev_team | Nhóm người sở hữu mini-app. Khác với nhóm người dùng. |
| Nhóm người dùng | user_group | Tập người dùng được thấy và mở một mini-app. |
| Đang kiểm tra | checking | Pipeline đang chạy. |
| Kiểm tra lỗi | check_failed | Hệ thống hỏng nên chưa kiểm xong. Không phải lỗi của gói. |
| Không hợp lệ | invalid | Gói hỏng, quá lớn, sai cấu trúc, hoặc manifest sai hay lệch với lúc tải lên. |
| Chờ duyệt | pending_review | Đã có báo cáo, chờ người duyệt. |
| Đã rút | withdrawn | Đội phát triển tự rút trước khi có quyết định duyệt. |
| Bị từ chối | rejected | Người duyệt không cho qua. |
| Đã duyệt | approved | Được phép phát hành, hiện không phát hành. |
| Đang phát hành | released | Người dùng trong nhóm được cấp mở được. |
| Đã thu hồi | revoked | Bị cấm vĩnh viễn. |
| Thu hồi | revoke | Hành động cấm vĩnh viễn một phiên bản, luôn kèm lý do. |
| Gỡ phát hành | unrelease | Hành động tạm ngừng, phiên bản quay về "Đã duyệt". |
| Phát hiện | finding | Một rủi ro trong báo cáo, có loại, mức độ, vị trí. |
| Báo nhầm | false_positive | Người duyệt xác nhận phát hiện không phải lỗi, kèm lý do. |
| Chấp nhận rủi ro | risk_accepted | Người duyệt xác nhận phát hiện là lỗi thật nhưng vẫn cho qua, kèm lý do. |
| Bí mật thật | confirmed_secret | Người duyệt xác nhận bí mật do công cụ quét tìm thấy là thật. Phiên bản chỉ còn bị từ chối hoặc được rút. |
| File mã | code_file | Mọi file chữ trong gói, nhận theo nội dung. |
| Mã không đọc được | unreadable_code | Loại phát hiện dành cho file đã minify. |
| Sự đồng ý | consent | Lựa chọn của một người dùng cho một quyền của một mini-app, gắn với lý do đã hiện. |
| Lý do xin quyền | permission_reason | Câu trong manifest nói mini-app cần quyền đó để làm gì. |
| Kiểm lại | recheck | Chạy lại pipeline cho một phiên bản đã có báo cáo. |
| Báo cáo | review_report | Kết quả của một lần kiểm tra. |
| Đáp án | answer_key | Danh sách lỗi cài sẵn trong bộ mẫu R8. |
| Phần giữ riêng | holdout | 8 gói mẫu chỉ mở ở lần đo cuối. |
| Chưa kiểm được | unchecked | Phần mã mà AI chưa đọc xong. Không phải một trạng thái của phiên bản. |
| Bộ quét | scanner | Container không có mạng, giải nén và quét gói. |
| Worker kiểm duyệt | worker | Tiến trình lấy việc, gọi LLM và ghi báo cáo. |
| Token danh tính mini-app | mini_app_token | Token ngắn hạn chỉ dùng cho backend của đúng một mini-app. |
| Phòng | department | Đơn vị của nhân viên. Mỗi người thuộc một phòng, mỗi phòng có một hoặc nhiều quản lý. |
| Nhóm quản lý cấp trên | senior_managers | Nhóm duyệt đơn của quản lý và đơn của phòng không có quản lý. |
| Đơn | request | Đơn hoàn ứng hoặc đơn nghỉ phép. |
| Mã gửi | submission_id | Mã gắn với một lần soạn đơn, dùng để gửi lại không bị trùng đơn. |
| Máy chủ lưu đơn | request_server | Máy chủ lưu và xử lý đơn của ba mini-app. |
| Khoá gửi thông báo | push_secret | Khoá riêng của mỗi mini-app. Máy chủ của mini-app dùng khoá này khi gửi thông báo qua nền tảng. |
| Đợt | phase | Giai đoạn làm trong backlog: đợt 1, 2, 3. |
