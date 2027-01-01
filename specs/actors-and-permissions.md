# Vai trò và quyền

## Vai trò

Hệ thống có bốn vai trò. Mọi tài khoản đều có vai trò người dùng. Một người giữ được nhiều vai trò: quyền của các vai trò cộng lại.

| Vai trò | Dùng | Làm được gì | Không được |
|---|---|---|---|
| Người dùng (user) | App chủ | Đăng nhập, mở mini-app của nhóm mình, đồng ý, từ chối và tắt quyền. | Vào CMS, nếu không có thêm vai trò khác. |
| Đội phát triển (developer) | CMS, SDK | Đăng ký mini-app, tải gói, rút phiên bản, xem báo cáo và số liệu của đội mình. | Chạm vào mini-app của đội khác. |
| Người duyệt (reviewer) | CMS | Xem báo cáo và mã, xử lý phát hiện, phê duyệt, từ chối, yêu cầu kiểm lại. | Duyệt gói của đội mà mình thuộc hoặc từng thuộc từ lúc gói được tải lên. |
| Quản trị viên (admin) | CMS | Phát hành, gỡ, thu hồi, quản lý nhóm, đội, vai trò, xem mọi số liệu và nhật ký. | Tự đổi vai trò của mình. Duyệt, nếu không có thêm vai trò người duyệt. |

Nhân viên, quản lý, quản lý cấp trên và kế toán đều có vai trò người dùng. Họ khác nhau ở phòng và nhóm:

| Actor | Làm được gì với đơn | Không được |
|---|---|---|
| Nhân viên | Gửi, xem và huỷ đơn của mình. | Xem đơn của người khác. |
| Quản lý | Xem, duyệt, từ chối đơn của nhân viên phòng mình. | Duyệt đơn của mình, của quản lý khác hoặc của phòng khác. |
| Quản lý cấp trên | Duyệt đơn của quản lý, của thành viên khác trong nhóm, của phòng không có quản lý và đơn chờ quản lý đủ 3 ngày làm việc. | Duyệt đơn của mình. |
| Kế toán | Xem đơn hoàn ứng đã duyệt của mọi phòng, xác nhận đã chi hoặc từ chối. Mở lại đơn do kế toán khác bấm nhầm. | Xác nhận hoặc mở lại đơn của mình. |

Hệ thống ngoài:

| Hệ thống | Dùng để | Khi hỏng thì sao |
|---|---|---|
| Hệ thống đăng nhập | Xác nhận tài khoản cho app chủ và CMS, theo OpenID Connect | Không đăng nhập mới được. Phiên còn hạn vẫn dùng được. |
| LLM | AI Agent đọc mã nguồn | Báo cáo ghi "chưa kiểm được", người duyệt vẫn làm việc được (UC-05, A2). |
| Kho gói | Lưu file .zip theo phiên bản. Dùng Cloudflare R2. | Không nộp được gói, không tải được gói mới. Mini-app đang mở chạy tiếp. |
| Firebase Cloud Messaging | Chuyển thông báo tới máy khi app chủ đang đóng | Thông báo không tới. Trạng thái đơn vẫn đổi, người dùng xem được khi mở mini-app. |
| Kho ảnh hoá đơn | Lưu ảnh hoá đơn trên Cloudflare R2 | Không gửi được đơn có ảnh, không xem được ảnh. Đơn không có ảnh vẫn gửi được. |
| Máy chủ lưu đơn | Lưu và xử lý đơn của ba mini-app | Không gửi và không duyệt được đơn. Các mini-app khác không bị ảnh hưởng. |

Pipeline là một tài khoản hệ thống, không phải vai trò. Pipeline ghi được báo cáo và làm CT-02, CT-03, CT-04. Pipeline không phê duyệt và không phát hành được (FR-6.5). Nhóm dự án là người đo độ chính xác của AI Agent (UC-10).

> [MÂU THUẪN: MT-1. SRS coi Cloudflare R2 là kho gói đã chốt. QD-63 và QD-69 còn chờ mentor trả lời CH-04, nhánh kia là thư mục trên ổ đĩa máy chủ.]

> [MÂU THUẪN: MT-2. SRS lưu ảnh hoá đơn trên Cloudflare R2. QD-98 (đề xuất) giữ ảnh trên máy chủ lưu đơn, không đưa lên dịch vụ nước ngoài.]

> [MÂU THUẪN: MT-3. SRS gửi thông báo từ máy chủ qua Firebase. QD-19 chỉ cho hiện thông báo trên máy. SRS mục 6.7 nói nhóm đã đổi QD-19, sổ chưa ghi.]

> [MÂU THUẪN: MT-12. SRS mục 2.2 ghi khi hệ thống đăng nhập hỏng, phiên còn hạn vẫn dùng được. QD-96 (đề xuất) đặt hạn token 5 phút, nên Keycloak hỏng quá 5 phút thì mọi phiên bị ngắt. Hai câu không trái hẳn nhau, nhưng "còn hạn" khi đó chỉ còn 5 phút.]

## Ma trận quyền

Ô "Không" nghĩa là vai trò đó không cho quyền này, vai trò khác vẫn có thể cho. Có ba điều cấm không vai trò nào vượt qua được: duyệt gói của đội mình (FR-7.7), tự đổi vai trò (FR-3.14), tự đổi đội của mình (FR-3.25). API kiểm các ô này ở máy chủ, không chỉ ẩn nút trên màn hình (SEC-2).

| Hành động | Quản trị viên | Người duyệt | Đội phát triển | Người dùng | Căn cứ |
|---|---|---|---|---|---|
| **App chủ** | | | | | |
| Xem danh sách, mở mini-app | Như người dùng | Như người dùng | Như người dùng | Được khi thuộc ít nhất một nhóm được cấp | FR-1.3 |
| Mở trang thông tin mini-app, đồng ý, từ chối, tắt, bật quyền | Như người dùng | Như người dùng | Như người dùng | Được, chỉ cho chính mình | FR-2.11 |
| Xem lựa chọn quyền của người khác | Không | Không | Không | Không | QD-88 |
| **Mini-app và phiên bản** | | | | | |
| Đăng nhập CMS | Được | Được | Được | Không | FR-3.1 |
| Đăng ký mini-app | Không | Không | Được, cho đội mình | Không | FR-3.2 |
| Đổi tên, mô tả, biểu tượng sau khi đăng ký | Không | Không | Không | Không | FR-3.2 |
| Tải gói lên | Không | Không | Được khi thuộc đội sở hữu | Không | FR-3.3 |
| Rút phiên bản | Không | Không | Được khi thuộc đội sở hữu và phiên bản chưa có quyết định | Không | FR-3.13 |
| Tạo, đổi khoá gửi thông báo | Không | Không | Được khi thuộc đội sở hữu | Không | FR-3.29 |
| Thu hồi khoá gửi thông báo | Được | Không | Được khi thuộc đội sở hữu | Không | FR-3.29 |
| Xem phiên bản, trạng thái, báo cáo, lịch sử duyệt | Được | Được | Được khi thuộc đội sở hữu | Không | FR-7.6 |
| Xem mã nguồn trong gói | Không | Được | Được khi thuộc đội sở hữu | Không | QD-53 |
| **Kiểm duyệt** | | | | | |
| Chạy lại phiên bản "Kiểm tra lỗi" | Được | Không | Không | Không | FR-5.11 |
| Yêu cầu kiểm lại | Không | Được khi không thuộc đội sở hữu từ lúc tải gói | Không | Không | FR-7.13 |
| Xử lý phát hiện, xác nhận file | Không | Được khi không thuộc đội sở hữu từ lúc tải gói | Không | Không | FR-7.8 |
| Phê duyệt, từ chối | Không | Được khi không thuộc đội sở hữu từ lúc tải gói | Không | Không | FR-7.7 |
| **Phát hành** | | | | | |
| Phát hành, đổi nhóm, gỡ phát hành | Được | Không | Không | Không | FR-3.5 |
| Thu hồi | Được | Không | Không | Không | FR-3.6 |
| **Quản trị** | | | | | |
| Tạo, sửa, xoá nhóm và đội, gán thành viên | Được, trừ thêm bớt chính mình khỏi đội. Không xoá được khi vướng FR-3.18 | Không | Không | Không | FR-3.7, FR-3.21, FR-3.25 |
| Gán phòng, quản lý phòng, nhóm kế toán | Được | Không | Không | Không | FR-3.27 |
| Đổi vai trò của người khác | Được | Không | Không | Không | FR-3.22 |
| Đổi vai trò của chính mình | Không | Không | Không | Không | FR-3.14 |
| Xem thống kê và lỗi | Được | Không | Được khi thuộc đội sở hữu | Không | FR-4.4 |
| Xem nhật ký thao tác | Được | Không | Không | Không | FR-3.8 |
| Sửa, xoá nhật ký hoặc lịch sử duyệt | Không | Không | Không | Không | FR-7.4 |

> [MÂU THUẪN: MT-6. SRS coi như đã có câu trả lời về đổi tên mini-app (FR-3.2), người làm app con, và số kế toán, quản lý cấp trên. Sổ quyết định còn để mở CH-01, CH-02, CH-03.]
