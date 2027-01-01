---
id: UC-01
context: identity
requirements: [R1, R3]
stories: [S1, S2, S3, S69]
repos: [backend, web, mobile]
---

# UC-01 Đăng nhập

**Actor:** Người dùng. Ba vai trò còn lại đăng nhập CMS theo cùng luồng.

## Điều kiện trước

- Người dùng có tài khoản còn hoạt động ở hệ thống đăng nhập.
- Máy có mạng.

## Luồng chính

1. Người dùng mở app chủ và bấm đăng nhập.
2. App mở trang của hệ thống đăng nhập.
3. Người dùng nhập tài khoản trên trang đó. App chủ không nhìn thấy mật khẩu.
4. Hệ thống đăng nhập xác nhận và trả phiên cho app.
5. App hiện các mini-app đang phát hành cho ít nhất một nhóm của người dùng.

## Luồng thay thế

- **A1.** Lần đầu đăng nhập: hệ thống tạo hồ sơ với vai trò người dùng, chưa thuộc nhóm nào. Danh sách trống và ghi "Chưa có mini-app nào dành cho bạn".
- **A2.** Phiên còn hạn: bỏ qua bước 2 đến 4.
- **A3.** Đăng xuất: app đóng mini-app đang mở, xoá dữ liệu web của mọi mini-app trên máy, huỷ phiên trên máy chủ và về màn hình đăng nhập. Máy này không còn nhận thông báo của người vừa đăng xuất.
- **A5.** Người khác đăng nhập sau khi phiên cũ hết hạn hoặc bị khoá: app xoá dữ liệu web của mọi mini-app trước khi vào.
- **A4.** Vào CMS: tài khoản chỉ có vai trò người dùng bị từ chối.

## Luồng lỗi

- **E1.** Sai tài khoản hoặc mật khẩu: trang đăng nhập báo lỗi, app không nhận được phiên.
- **E2.** Mất mạng lúc đăng nhập: app báo không có kết nối và cho thử lại. Mất mạng lúc đăng xuất thì app vẫn xoá phiên trên máy, có mạng lại mới huỷ phiên trên máy chủ.

## Kết quả

Người dùng có phiên hợp lệ. Mở mini-app không phải đăng nhập lại.

## Log

- Mã người dùng
- Thời điểm và kết quả

## Tiêu chí nghiệm thu

| Mã | Given | When | Then | Yêu cầu |
|---|---|---|---|---|
| AC-01.1 | Mini-app X và Y đang phát hành cho nhóm Nhân sự, An thuộc nhóm này | An đăng nhập một lần, mở X rồi mở Y | Không có màn hình đăng nhập nào hiện lại | FR-1.1 |
| AC-01.2 | X và Y phát hành cho nhóm Nhân sự của An. Mini-app Z chỉ phát hành cho nhóm Kế toán, An không thuộc nhóm đó | An xem danh sách mini-app | Danh sách có X và Y, không có Z | FR-1.3 |
| AC-01.3 | An đã đăng nhập và đang mở X | An đăng xuất | X bị đóng, app không mở được mini-app nào, phiên cũ không làm mới được | FR-1.2 |
| AC-01.4 | An chỉ có vai trò người dùng | An đăng nhập CMS, rồi gọi thẳng API danh sách chờ duyệt bằng phiên của mình | Cả hai bị từ chối | FR-3.1 |
| AC-01.5 | An nhập sai mật khẩu | An bấm đăng nhập | App không hiện danh sách mini-app | FR-1.1 |
| AC-01.6 | An dùng X, X lưu khoá "k", An đăng xuất | Bình đăng nhập trên cùng máy, mở X | X không đọc được khoá "k" | FR-1.17 |
| AC-01.7 | Phiên của An hết hạn, An không đăng xuất. X đã lưu khoá "k", An có một lựa chọn "tắt camera" chưa gửi được | Bình đăng nhập trên cùng máy, mở X | X không đọc được khoá "k". Máy chủ không có bản ghi nào của Bình. An đăng nhập lại thì lựa chọn của An được gửi | FR-1.17, FR-2.20 |
| AC-01.8 | An đang mất mạng | An bấm đăng xuất, sau đó máy có mạng lại | App về màn hình đăng nhập ngay và không mở được mini-app nào. Có mạng lại thì phiên cũ không làm mới được | FR-1.25 |

> [MÂU THUẪN: MT-5. SRS ghi năm điểm này là phương án đã chọn: Android, Keycloak, LLM bên ngoài, bộ mẫu tự làm, hạn 30/04/2027. QD-36 và QD-01 nói M1 đến M5 còn chờ mentor và không có mặc định. Riêng việc giữ Keycloak đã chốt ở QD-75, M2 chỉ còn hỏi có nối SSO công ty không.]
