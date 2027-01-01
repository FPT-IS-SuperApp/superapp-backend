---
id: UC-03
context: release
requirements: [R2]
stories: [S8, S9, S10, S12, S13, S14, S15, S72]
repos: [backend, web, mobile]
---

# UC-03 Cho phép mini-app dùng tính năng

**Actor:** Người dùng

## Điều kiện trước

- Mini-app đang mở (UC-02).
- Phiên bản đang chạy có khai quyền cần dùng, kèm lý do.

## Luồng chính

1. Mini-app gọi một tính năng qua SDK lúc đang ở nền trước, ví dụ chụp ảnh.
2. App xác định mini-app nào gọi và kiểm quyền có trong phiên bản đã duyệt.
3. App thấy người dùng chưa chọn gì cho quyền này, nên hiện hộp hỏi.
4. Hộp hỏi ghi: tên mini-app, tên đội phát triển, loại dữ liệu hoặc tính năng, lý do, và chỗ tắt quyền sau này.
5. Người dùng đồng ý.
6. App lưu lựa chọn lên máy chủ.
7. App xin quyền của hệ điều hành nếu cần, thực hiện tính năng và trả kết quả cho mini-app.

## Luồng thay thế

- **A1.** Đã đồng ý và lý do không đổi: bỏ qua bước 3 đến 6.
- **A2.** Đã có lựa chọn nhưng bản mới đổi lý do: hỏi lại từ bước 3, kể cả khi lựa chọn cũ là từ chối hoặc tắt.
- **A3.** Người dùng từ chối: app lưu lựa chọn, trả mã lỗi "bị từ chối quyền". Mini-app vẫn chạy. Lần gọi sau trả mã lỗi ngay, không hỏi lại khi lý do chưa đổi.
- **A4.** Người dùng đóng hộp hỏi mà không chọn: coi là không đồng ý cho lời gọi đó, không lưu thành từ chối. App chỉ hỏi lại từ lần mở mini-app sau.
- **A5.** Máy chủ của mini-app gửi thông báo: hệ thống kiểm quyền, nhóm và lựa chọn của người nhận rồi chuyển tới máy, kể cả khi app đang đóng. Người nhận bấm thông báo thì mở đúng mini-app.

## Luồng lỗi

- **E1.** Quyền không có trong phiên bản đã duyệt: app trả mã lỗi "chưa khai quyền", không hiện hộp hỏi và ghi một lỗi gọi JS bridge.
- **E2.** Bấm đồng ý mà không lưu được: app không thực hiện tính năng, trả mã lỗi "chưa lưu được lựa chọn". Lần gọi sau hỏi lại. Bấm từ chối mà không lưu được thì app nhớ trên máy và gửi sau.
- **E3.** Hệ điều hành từ chối quyền: app trả mã lỗi riêng, khác với A3.
- **E4.** Máy chủ gửi thông báo với khoá sai, khoá đã thu hồi hoặc khoá của mini-app khác: từ chối.
- **E5.** Người nhận bị khoá tài khoản, hoặc mini-app đã gỡ hay thu hồi: không gửi, trả mã lỗi chung.

## Kết quả

Máy chủ có bản ghi: ai, mini-app, quyền, lý do đã hiện, phiên bản, lựa chọn, thời điểm.

## Log

- Lựa chọn: người dùng, mini-app, quyền, lý do đã hiện, phiên bản, thời điểm
- Lỗi gọi JS bridge nếu có

## Tiêu chí nghiệm thu

| Mã | Given | When | Then | Yêu cầu |
|---|---|---|---|---|
| AC-03.1 | X khai quyền camera với lý do "Quét mã trên thiết bị", An chưa từng dùng | X gọi chụp ảnh | Hộp hỏi hiện tên X, tên đội, "camera", đúng câu lý do và chỗ tắt quyền. Trước khi An chọn, camera không bật | FR-2.3, FR-2.9 |
| AC-03.2 | An đã đồng ý camera cho X, chưa chọn gì cho mini-app Y | Y gọi chụp ảnh | Hộp hỏi hiện cho Y | FR-2.3 |
| AC-03.3 | X khai user.profile, An chưa chọn | X đọc thông tin người dùng | Hộp hỏi hiện trước. An đồng ý thì X nhận mã, tên hiển thị, nhóm, không có token | FR-2.8, FR-2.4 |
| AC-03.4 | An đã đồng ý camera ở X 1.0, bản 1.1 giữ nguyên lý do | X 1.1 gọi chụp ảnh, An bấm chụp | Không có hộp hỏi, X nhận ảnh | FR-2.5 |
| AC-03.5 | Như trên, nhưng bản 1.1 đổi lý do | X 1.1 gọi chụp ảnh | Hộp hỏi hiện lại với lý do mới | FR-2.10 |
| AC-03.6 | An đã từ chối camera cho X, lý do chưa đổi | X gọi chụp ảnh 10 lần liên tiếp | Không có hộp hỏi nào, cả 10 lần trả mã lỗi "bị từ chối quyền", X không bị đóng | FR-2.14 |
| AC-03.7 | X gọi chụp ảnh, hộp hỏi đang hiện | An đóng hộp hỏi mà không chọn, X gọi lại ngay | Cả hai lời gọi trả mã lỗi "chưa có lựa chọn", không có hộp hỏi thứ hai. Mở lại X rồi gọi thì hộp hỏi hiện | FR-2.13 |
| AC-03.8 | X không khai camera | X gọi chụp ảnh | Trả mã lỗi "chưa khai quyền", không có hộp hỏi, CMS có một lỗi JS bridge của X | FR-2.2, FR-4.2 |
| AC-03.9 | An vừa đồng ý camera cho X | Đọc bản ghi trên máy chủ | Có đủ 7 trường ở phần kết quả sau | FR-2.11 |
| AC-03.10 | X khai quyền thông báo, An đã đồng ý | X gọi gửi thông báo | Thông báo hiện trên máy của An, có tên X | FR-2.6 |
| AC-03.11 | Một mini-app thử đi 7 đường: getUserMedia, thẻ chọn file có capture, định vị, Notification API, đường dẫn intent:// và scheme lạ, iframe khác nguồn gọi bridge, gọi bridge thẳng không qua SDK | Chạy hai lần: mini-app không khai quyền nào, và mini-app đã được đồng ý camera | Cả hai lần, 6 đường đầu bị chặn. Đường thứ 7 trả mã lỗi "chưa khai quyền" ở lần đầu, và chạy như gọi qua SDK ở lần hai | FR-2.1 |
| AC-03.12 | X khai user.profile, An đã đồng ý | X xin token danh tính, backend của X và của Y cùng kiểm token đó | Backend của X nhận ra An. Backend của Y từ chối. Sau 5 phút, backend của X cũng từ chối | FR-2.17 |
| AC-03.13 | X khai user.profile, An đã từ chối | X xin token danh tính | Trả mã lỗi "bị từ chối quyền", không có token nào được cấp | FR-2.17 |
| AC-03.14 | An đã từ chối camera ở X 1.0, bản 1.1 đổi lý do | X 1.1 gọi chụp ảnh | Hộp hỏi hiện với lý do mới | FR-2.10 |
| AC-03.15 | X khai camera, An chưa chọn, API lưu lựa chọn đang lỗi | X gọi chụp ảnh, An bấm đồng ý | X nhận mã lỗi "chưa lưu được lựa chọn", camera không bật. Lần gọi sau hộp hỏi hiện lại | FR-2.18 |
| AC-03.16 | An đã đồng ý camera cho X, hệ điều hành từ chối camera cho app chủ | X gọi chụp ảnh | X nhận mã lỗi "hệ điều hành từ chối", khác mã "bị từ chối quyền" | FR-2.19 |
| AC-03.17 | An đã đồng ý camera cho X | X gọi chụp ảnh lúc app chủ ở nền | Lời gọi trả mã lỗi "không ở nền trước", camera không bật | FR-2.21 |
| AC-03.18 | An đã đồng ý camera cho X | X gọi chụp ảnh, An chưa bấm chụp rồi bấm huỷ | Màn hình camera của app hiện. X không nhận được ảnh nào, chỉ nhận mã lỗi "người dùng huỷ" | FR-2.22 |
| AC-03.19 | An đã đồng ý user.profile, sau đó bị bỏ khỏi mọi nhóm được cấp X. Lần khác, An còn nhóm nhưng bản đang chạy đã bị thu hồi | Gọi thẳng API xin token cho X bằng phiên của An | Cả hai lần bị từ chối | FR-2.17 |
| AC-03.20 | An thuộc nhóm Nhân sự, đang dùng nốt X 1.0 đã bị gỡ phát hành, đã đồng ý user.profile | X xin token danh tính | Được cấp token | FR-2.17 |
| AC-03.21 | An đã từ chối camera với lý do "Quét mã". Bản mới ghi "Quét mã." | X gọi chụp ảnh | Không có hộp hỏi, X nhận mã lỗi "bị từ chối quyền" | FR-2.10, FR-2.14 |
| AC-03.22 | An đã đồng ý user.profile cho X. Lần một tài khoản của An bị khoá, lần hai phiên của An hết hiệu lực | X xin token danh tính | Cả hai lần bị từ chối | FR-2.17 |
| AC-03.23 | X khai quyền notification, An đã đồng ý, An đã vuốt tắt app chủ, máy có mạng | Máy chủ của X gửi thông báo cho An | Thông báo hiện trên máy của An, có tên X | FR-2.24 |
| AC-03.24 | Bốn lần thử: X không khai quyền, An không thuộc nhóm được cấp, An chưa chọn, An đã tắt quyền | Máy chủ của X gửi thông báo cho An | An không nhận thông báo nào. Máy chủ của X nhận cùng một mã lỗi ở cả bốn lần | FR-2.24 |
| AC-03.25 | An đăng xuất lúc mất mạng, Bình đăng nhập trên cùng máy | Máy chủ của X gửi thông báo cho An | Thông báo của An không hiện trên máy đó | FR-2.25 |
| AC-03.26 | An có một thông báo của X. Ba lần thử: An đang đăng nhập, An đã đăng xuất, X đã bị gỡ phát hành | An bấm thông báo | Lần một mở X. Lần hai đăng nhập xong mới mở X. Lần ba không mở và báo tạm ngừng | FR-2.26 |
| AC-03.27 | Bốn lần thử: khoá đúng của X, khoá sai, khoá cũ đã đổi, khoá của Y | Máy chủ gọi API gửi thông báo cho X | Chỉ lần đầu được nhận | FR-2.27, FR-3.29 |
| AC-03.28 | An đã đồng ý nhận thông báo của X. Ba lần thử: tài khoản của An bị khoá, X bị gỡ phát hành, X bị thu hồi | Máy chủ của X gửi thông báo cho An | An không nhận thông báo nào. Máy chủ của X nhận cùng một mã lỗi | FR-2.28 |

> [MÂU THUẪN: MT-3. SRS gửi thông báo từ máy chủ qua Firebase. QD-19 chỉ cho hiện thông báo trên máy. SRS mục 6.7 nói nhóm đã đổi QD-19, sổ chưa ghi.]
