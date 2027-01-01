---
id: UC-02
context: release
requirements: [R1, R4]
stories: [S4, S6, S7, S17, S27, S61, S62, S73]
repos: [backend, mobile]
---

# UC-02 Mở và dùng mini-app

**Actor:** Người dùng

## Điều kiện trước

- Người dùng đã đăng nhập (UC-01).
- Mini-app có một phiên bản "Đang phát hành" cho ít nhất một nhóm của người dùng.
- Máy có mạng.

## Luồng chính

1. Người dùng chọn mini-app.
2. App hỏi máy chủ phiên bản đang phát hành cho người này.
3. Máy chủ trả số phiên bản, mã băm, chữ ký, quyền, domain và các lựa chọn quyền đã lưu.
4. App tải gói nếu máy chưa có gói của phiên bản đó.
5. App kiểm mã băm và chữ ký.
6. App chạy gói trong vùng dữ liệu riêng của mini-app và ghi một lượt mở.
7. Trong lúc mini-app ở nền trước, app hỏi trạng thái phiên bản mỗi 60 giây.
8. Người dùng đóng mini-app.

## Luồng thay thế

- **A1.** Có phiên bản mới từ lần mở trước: app tải và chạy bản mới, rồi xoá gói cũ.
- **A2.** Bản đang mở bị thay thế hoặc gỡ phát hành: người dùng dùng nốt, kể cả khi bản mới không cấp cho nhóm của họ. Lần mở sau theo bản đang phát hành. Nếu bản đang mở bị thu hồi sau đó thì theo E1.
- **A3.** App xuống nền rồi quay lại: lúc xuống nền, app dừng mã và kết nối mạng của mini-app. Lúc quay lại, app che mini-app và hỏi trạng thái, chờ tối đa 5 giây. Hỏi được thì làm theo kết quả, dù đã ở nền bao lâu. Không hỏi được thì theo A4.
- **A4.** Không hỏi được trạng thái khi đang mở: mini-app chạy tiếp tới khi đủ 5 phút từ lần hỏi thành công cuối, sau đó theo E2.

## Luồng lỗi

- **E1.** Bản đang mở bị thu hồi: app đóng mini-app, báo "Mini-app đã bị thu hồi" và xoá gói khỏi máy.
- **E2.** Quá 5 phút không hỏi được trạng thái: app đóng mini-app và báo "Mất kết nối quá 5 phút". Máy chủ trả lỗi cũng tính là không hỏi được.
- **E3.** Không có mạng lúc mở: app không mở và báo không có kết nối, kể cả khi đã có gói.
- **E4.** Sai mã băm hoặc chữ ký: app xoá gói, không mở và báo gói không hợp lệ.
- **E5.** Không còn thuộc nhóm nào của bản đang chạy, bị khoá hoặc hết phiên: app đóng mini-app ở lần hỏi kế tiếp và báo không còn quyền mở.
- **E6.** App chủ cũ hơn minHostVersion: app không mở và nhắc cập nhật.
- **E7.** Tải gói lỗi: tải dở dang, máy hết dung lượng hoặc máy chủ lỗi thì app xoá phần đã tải, báo đúng nguyên nhân, cho thử lại và ghi một lỗi tải gói.
- **E8.** Bấm mini-app đã bị gỡ phát hành từ danh sách cũ: app không mở, báo tạm ngừng và tải lại danh sách.
- **E9.** Mini-app treo hoặc sập: app chỉ đóng mini-app đó, báo lỗi và cho bấm "Thử lại". App chủ vẫn chạy.
- **E10.** Khoá ký của gói đã bị thu hồi: app đóng mini-app, xoá gói và tải lại gói đã ký bằng khoá dự phòng ở lần mở sau.

## Kết quả

Mỗi lần chạy được gói có đúng một lượt mở. Bản đã thu hồi bị đóng trong 65 giây khi hỏi được trạng thái, hoặc sau 5 phút 5 giây khi không hỏi được.

## Log

- Mini-app, phiên bản, thời điểm và mã sự kiện, không ghi người mở
- Lỗi JavaScript và lỗi tải gói nếu có

## Tiêu chí nghiệm thu

| Mã | Given | When | Then | Yêu cầu |
|---|---|---|---|---|
| AC-02.1 | Gói của mini-app X đã nằm trên máy và bị sửa một byte | Người dùng mở X | X không chạy, app báo gói không hợp lệ, gói bị xoá | FR-1.4, FR-1.8 |
| AC-02.2 | Máy đã có gói X 1.0, quản trị viên vừa phát hành X 1.1 | Người dùng mở X | X chạy bản 1.1 | FR-1.6 |
| AC-02.3 | X 1.0 đang mở ở nền trước, máy có mạng | Quản trị viên thu hồi X 1.0 | Trong 65 giây, X bị đóng, app báo "Mini-app đã bị thu hồi", gói 1.0 không còn trên máy | FR-1.7, FR-1.9, FR-1.10 |
| AC-02.4 | X đang mở, lần hỏi trạng thái thành công cuối ở phút 0 | Tắt mạng ngay sau đó | Ở phút thứ 4 X vẫn chạy. Chậm nhất 5 phút 5 giây X bị đóng, app báo mất kết nối | FR-1.11 |
| AC-02.5 | X 1.0 đang mở, app chủ bị đưa xuống nền 10 phút, trong lúc đó 1.0 bị thu hồi | Người dùng quay lại app chủ, máy có mạng | Người dùng không bấm được gì trong X trước khi X bị đóng | FR-1.12 |
| AC-02.6 | Máy đã có gói X đang phát hành, máy ở chế độ máy bay | Người dùng mở X | X không mở, app báo không có kết nối | FR-1.13, FR-1.8 |
| AC-02.7 | X 1.0 đang mở | Quản trị viên phát hành X 1.1 | X 1.0 chạy tiếp quá 65 giây. Đóng rồi mở lại thì chạy 1.1 | FR-1.15, FR-1.6 |
| AC-02.8 | Mini-app A lưu khoá "k" vào cookie, localStorage, IndexedDB và Cache Storage | Mini-app B đọc khoá "k" ở cả bốn nơi | B không nhận được giá trị nào | FR-1.5 |
| AC-02.9 | X đang mở, phát hành cho nhóm Nhân sự | Quản trị viên bỏ An khỏi nhóm Nhân sự, An không còn nhóm nào khác được cấp X | Trong 65 giây X bị đóng, app báo không còn quyền mở, X không còn trong danh sách | FR-1.14, FR-3.7 |
| AC-02.10 | Mini-app X chưa có lượt mở nào | Người dùng mở X 5 lần, mỗi lần đưa xuống nền một lần rồi quay lại, máy có mạng | Trong 5 phút, CMS hiện đúng 5 lượt mở cho đúng phiên bản | FR-4.1 |
| AC-02.11 | App chủ bản 0.2.0, X khai minHostVersion 0.3.0 | Người dùng mở X | X không mở, app nhắc cập nhật app chủ | FR-1.16 |
| AC-02.12 | Gói X đúng mã băm nhưng được ký bằng khoá khác | Người dùng mở X | X không chạy, app báo gói không hợp lệ | FR-1.4 |
| AC-02.13 | Gói X 1.0 đã có trên máy, X không mở, màn hình còn hiện danh sách cũ. X 1.0 vừa bị thu hồi | Người dùng bấm X | X không mở, app báo "Mini-app đã bị thu hồi", gói 1.0 bị xoá | FR-1.7, FR-1.8 |
| AC-02.14 | X đang mở, bản đang chạy vẫn đang phát hành | Đưa app chủ xuống nền 10 phút rồi quay lại, máy có mạng | X dùng tiếp được, giữ nguyên màn hình, không có thông báo mất kết nối | FR-1.12 |
| AC-02.15 | X đang mở, lần hỏi thành công cuối cách đây 1 phút | Đưa app xuống nền, tắt mạng, quay lại sau 1 phút | Sau tối đa 5 giây X dùng tiếp được. X bị đóng khi đủ 5 phút từ lần hỏi thành công cuối, sai số 5 giây | FR-1.12, FR-1.11 |
| AC-02.16 | An thuộc nhóm Nhân sự, đang mở X 1.0 cấp cho Nhân sự | Phát hành X 1.1 chỉ cho nhóm Kế toán | X 1.0 chạy tiếp quá 65 giây. An đóng rồi về danh sách thì không thấy X | FR-1.15 |
| AC-02.17 | An đang mở X | Tài khoản của An bị khoá | Khi hệ thống đăng nhập trả lời được, trong 65 giây X bị đóng, app báo không còn quyền mở. Không trả lời thì tính theo hạn của token | FR-1.14 |
| AC-02.18 | X vẽ kín vùng hiển thị của nó bằng một màn hình đăng nhập giả | Người dùng nhìn màn hình rồi bấm nút đóng của app | Tên X và nút đóng luôn hiện, X bị đóng | FR-1.18 |
| AC-02.19 | X nạp một script từ domain đã khai, chạy một chuỗi bằng eval, gắn thuộc tính onclick lấy từ mạng, mở blob:, javascript: và một iframe tới trang của domain đã khai | Người dùng mở X | Không đoạn mã nào trong sáu đường đó chạy, iframe không tải trang | FR-1.19 |
| AC-02.20 | X gửi một lời gọi ra domain đã khai mỗi 10 giây | Đưa app chủ xuống nền 3 phút | Từ giây thứ 5 sau khi xuống nền, domain không nhận được lời gọi nào | FR-1.20 |
| AC-02.21 | CMS lưu tên "Nghỉ phép". Phiên bản đang chạy có tiêu đề trang là "Bảng lương" | Người dùng mở X, rồi X xin quyền camera | Danh sách, thanh trên cùng và hộp hỏi đều ghi "Nghỉ phép" | FR-1.21, FR-1.18 |
| AC-02.22 | Máy có mạng, API trả lỗi 500 | Người dùng mở X | X không mở, app báo không có kết nối | FR-1.13 |
| AC-02.23 | X có thẻ script nạp lib.txt nằm trong gói, file này chứa JavaScript | Người dùng mở X | Mã trong lib.txt không chạy | FR-1.19 |
| AC-02.24 | An bị bỏ khỏi mọi nhóm được cấp X. Máy của An còn gói X và màn hình còn danh sách cũ | An bấm X | X không mở, app báo không còn quyền mở | FR-1.3, FR-3.7 |
| AC-02.25 | Ba lần thử: ngắt mạng khi gói tải được một nửa, máy hết dung lượng, kho gói trả lỗi 500 | Người dùng mở X | X không chạy, phần đã tải bị xoá, ba thông báo nêu đúng ba nguyên nhân, có nút thử lại | FR-1.22 |
| AC-02.26 | X khai domain api.a.com. API này trả lệnh chuyển hướng sang la.com. X cũng mở WebSocket tới la.com và tải ảnh từ la.com | Người dùng mở X | la.com không nhận được kết nối nào. Lời gọi tới api.a.com vẫn tới nơi | FR-1.23 |
| AC-02.27 | Hai lần thử: X chạy vòng lặp không dừng, và tiến trình WebView của X bị tắt | Người dùng bấm vào X, chờ 10 giây | X bị đóng, app chủ vẫn dùng được, có nút thử lại và X không tự mở lại. Mỗi lần có đúng một lỗi được ghi | FR-1.24 |
| AC-02.28 | Máy có gói X 1.0, X 1.1 vừa phát hành. Lần một mạng ngắt giữa chừng, lần hai tải xong | Người dùng mở X | Lần một gói 1.0 còn trên máy và không chạy. Lần hai X chạy 1.1, gói 1.0 không còn trên máy | FR-1.26 |
| AC-02.29 | X đang mở bằng gói ký bằng khoá A. Khoá A bị lộ, nhóm đã ký lại X bằng khoá dự phòng | Máy chủ gửi một lệnh thu hồi khoá A ký sai, rồi một lệnh ký bằng khoá dự phòng | Lệnh đầu bị bỏ qua. Sau lệnh thứ hai, trong 65 giây X bị đóng và gói cũ bị xoá. Mở lại thì X chạy gói đã ký lại. Gói khác ký bằng khoá A bị từ chối | FR-1.27 |

> [MÂU THUẪN: MT-11. SRS thu hồi khoá ký bị lộ bằng lệnh gửi tới app (FR-1.27, SEC-3, RR-20). QD-72 chỉ bỏ khoá cũ khi ra bản app mới, và chấp nhận app chưa cập nhật còn tin khoá đã lộ.]
