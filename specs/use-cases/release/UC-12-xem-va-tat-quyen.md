---
id: UC-12
context: release
requirements: [R2]
stories: [S11]
repos: [backend, mobile]
---

# UC-12 Xem và tắt quyền đã cho

**Actor:** Người dùng

## Điều kiện trước

- Người dùng đã đăng nhập.
- Mini-app đang có trong danh sách, hoặc người dùng từng chọn quyền cho nó. Mini-app đã bị gỡ hoặc thu hồi vẫn mở được trang này.

## Luồng chính

1. Người dùng mở trang thông tin của một mini-app trong app chủ.
2. App hiện các quyền và lý do, lựa chọn hiện tại, thời điểm chọn, và danh sách domain mà mini-app được gọi tới.
3. Người dùng tắt một quyền.
4. App chặn quyền đó ngay và lưu lựa chọn lên máy chủ.

## Luồng thay thế

- **A1.** Bật lại quyền đã tắt hoặc đã từ chối: app hiện lý do hiện hành. Người dùng bật thì tính là một lần đồng ý mới.
- **A2.** Tắt khi mất mạng: app chặn ngay trên máy. Có mạng lại thì app gửi lựa chọn này trước, rồi mới nhận lựa chọn từ máy chủ.
- **A3.** Người dùng có máy thứ hai: máy đó nhận thay đổi ở lần hỏi trạng thái kế tiếp hoặc lần mở kế tiếp.

## Luồng lỗi

- **E1.** Bật khi mất mạng: app không bật và báo cần kết nối.

## Kết quả

Bản ghi đồng ý cũ vẫn giữ. Có thêm một bản ghi cho lựa chọn mới. Trang ghi rõ: tắt quyền không lấy lại dữ liệu mini-app đã nhận.

## Log

- Lựa chọn mới và thời điểm
- Lý do hiện hành và phiên bản

## Tiêu chí nghiệm thu

| Mã | Given | When | Then | Yêu cầu |
|---|---|---|---|---|
| AC-12.1 | An đã đồng ý camera cho X, X đang mở | An tắt camera, X gọi chụp ảnh | X nhận mã lỗi "bị từ chối quyền", camera không bật, không có hộp hỏi | FR-2.12 |
| AC-12.2 | An đã từ chối camera cho X | An bật camera ở trang thông tin, X gọi chụp ảnh, An bấm chụp | X nhận ảnh, không có hộp hỏi. Máy chủ có bản ghi đồng ý mới | FR-2.16, FR-2.11 |
| AC-12.3 | Máy đang mất mạng dưới 5 phút, X đang mở | An tắt camera, X gọi chụp ảnh, rồi bật mạng | X bị từ chối ngay. Trong 65 giây sau khi có mạng, máy chủ có bản ghi tắt và X vẫn bị từ chối | FR-2.12, FR-2.20 |
| AC-12.4 | X khai 2 quyền và 2 domain | An mở trang thông tin của X | Thấy đủ 2 quyền kèm lý do, lựa chọn hiện tại, thời điểm chọn, và 2 domain | FR-2.15 |
| AC-12.5 | An đã tắt camera cho X, máy mất mạng | An bật camera | App không bật, báo cần kết nối. X vẫn bị từ chối | FR-2.23 |
| AC-12.6 | An đăng nhập trên hai máy, X đang mở trên máy thứ hai, camera đã đồng ý | An tắt camera trên máy thứ nhất | Trong 65 giây, X trên máy thứ hai bị từ chối khi gọi chụp ảnh | FR-2.20 |
| AC-12.7 | X đã bị thu hồi, An từng đồng ý camera | An mở trang thông tin của X, tắt camera | Tắt được, máy chủ có bản ghi | FR-2.15 |
