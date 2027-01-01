---
id: UC-11
context: identity
requirements: [R3]
stories: [S18, S19, S70]
repos: [backend, web]
---

# UC-11 Quản lý nhóm, phòng, đội và vai trò

**Actor:** Quản trị viên

## Điều kiện trước

- Người làm có vai trò quản trị viên.
- Người được gán đã có hồ sơ trong hệ thống.

## Luồng chính

1. Quản trị viên tạo một nhóm người dùng.
2. Quản trị viên thêm người vào nhóm.
3. Hệ thống lưu và ghi nhật ký. Thay đổi có hiệu lực ở lần gọi API kế tiếp của người đó.

## Luồng thay thế

- **A1.** Đội phát triển: quản trị viên tạo đội, thêm hoặc bớt thành viên. Hệ thống lưu thời điểm vào và ra của từng người. Vào đội không tự có vai trò đội phát triển.
- **A2.** Vai trò: quản trị viên thêm hoặc bớt vai trò của người khác. Một người giữ được nhiều vai trò.
- **A3.** Không có quản trị viên nào còn hoạt động: gồm cả lần cài đầu. Hệ thống cấp vai trò cho tài khoản ghi trong cấu hình máy chủ khi khởi động. Giá trị đã dùng thì không dùng lại, phải ghi giá trị mới.
- **A4.** Phòng: quản trị viên gán mỗi người vào một phòng, gán quản lý cho phòng, thêm người vào nhóm quản lý cấp trên và nhóm kế toán.

## Luồng lỗi

- **E1.** Tự đổi vai trò của mình, tự thêm hoặc bớt mình khỏi một đội: từ chối.
- **E2.** Xoá nhóm đang được cấp cho bản đang phát hành: từ chối, báo tên mini-app.
- **E3.** Xoá đội còn sở hữu mini-app: từ chối, báo tên mini-app.
- **E4.** Người làm đã mất vai trò quản trị viên từ lúc mở trang: từ chối.
- **E5.** Phòng không có quản lý, hoặc nhóm quản lý cấp trên, nhóm kế toán có dưới hai người: vẫn lưu, CMS hiện cảnh báo.

## Kết quả

Nhật ký có người làm, người bị tác động, giá trị cũ, giá trị mới, thời điểm.

## Log

- Người làm và người bị tác động
- Giá trị cũ, giá trị mới và thời điểm

## Tiêu chí nghiệm thu

| Mã | Given | When | Then | Yêu cầu |
|---|---|---|---|---|
| AC-11.1 | Dung là quản trị viên | Dung gọi API thêm vai trò người duyệt cho chính mình, rồi bỏ vai trò quản trị viên của mình | Cả hai bị từ chối | FR-3.14 |
| AC-11.2 | Có quản trị viên Dung và Giang | Dung thêm vai trò người duyệt cho An | An duyệt được ngay ở lần gọi kế tiếp. Nhật ký ghi Dung, An, vai trò cũ và mới, thời điểm | FR-3.22, FR-3.15 |
| AC-11.3 | Dung và Giang là hai quản trị viên duy nhất | Cả hai cùng lúc bỏ vai trò quản trị viên của người kia | Đúng một yêu cầu thành công. Hệ thống còn một quản trị viên | FR-3.17 |
| AC-11.4 | Nhóm Nhân sự đang được cấp X đang phát hành | Xoá nhóm Nhân sự | Bị từ chối, báo tên X | FR-3.18 |
| AC-11.5 | Đội Alpha sở hữu X | Xoá đội Alpha | Bị từ chối, báo tên X | FR-3.18 |
| AC-11.6 | Bình chưa thuộc đội nào, có vai trò đội phát triển | Quản trị viên thêm Bình vào đội Alpha | Bình tải được gói cho mini-app của Alpha. Hệ thống có thời điểm Bình vào đội | FR-3.16 |
| AC-11.7 | Dung là quản trị viên kiêm người duyệt, thuộc đội Alpha | Dung tự bớt mình khỏi Alpha, rồi tự thêm mình vào Beta | Cả hai bị từ chối | FR-3.25 |
| AC-11.8 | Dung là quản trị viên | Dung tạo đội Gamma, đổi tên thành Delta | Đội Delta có trong danh sách. Nhật ký có hai dòng, dòng đổi tên có tên cũ và mới | FR-3.21, FR-3.15 |
| AC-11.9 | Ba lần thử: hệ thống mới cài với cấu hình ghi Dung; quản trị viên duy nhất bị khoá và cấu hình chưa đổi; như lần hai nhưng cấu hình có giá trị mới ghi Giang | Khởi động lại máy chủ | Lần một Dung là quản trị viên. Lần hai không ai được cấp. Lần ba Giang là quản trị viên. Nhật ký ghi người làm là "hệ thống" | FR-3.23 |
| AC-11.10 | Đã chuẩn bị sẵn phiên bản ở từng trạng thái | Làm lần lượt 14 thao tác, xem nhật ký sau mỗi lần: tải gói, rút, kiểm lại, chạy lại, đánh dấu phát hiện, duyệt, phát hành, đổi nhóm, gỡ, thu hồi, mở mã nguồn, tạo nhóm, đổi thành viên, đổi vai trò. Rồi thử sửa và xoá một dòng qua API | Mỗi thao tác thêm đúng một dòng có người làm, thời điểm, đối tượng. Không sửa, không xoá được | FR-3.8, FR-3.15 |
| AC-11.11 | Chi chỉ có vai trò người duyệt | Chi gọi API nhật ký thao tác | Bị từ chối | FR-3.1 |
| AC-11.12 | Đội Gamma không có mini-app, Bình vào Gamma lúc 9 giờ | Quản trị viên bớt Bình lúc 10 giờ, rồi xoá Gamma | Hệ thống có thời điểm vào và ra của Bình. Gamma không còn trong danh sách | FR-3.16, FR-3.21 |
| AC-11.13 | An thuộc phòng Kinh doanh | Quản trị viên gán An sang phòng Kỹ thuật | An chỉ còn thuộc phòng Kỹ thuật. Nhật ký ghi phòng cũ và mới | FR-3.27, FR-3.15 |
| AC-11.14 | Phòng Kinh doanh có một quản lý. Nhóm kế toán có hai người | Bớt quản lý đó, rồi bớt một kế toán | Cả hai được lưu. CMS cảnh báo phòng Kinh doanh không có quản lý và nhóm kế toán chỉ còn một người | FR-3.27 |
