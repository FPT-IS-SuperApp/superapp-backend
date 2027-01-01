---
id: UC-16
context: request
requirements: [R9]
stories: [S51, S52, S60, S71, S77]
repos: [backend, web]
---

# UC-16 Gửi đơn hoàn ứng

**Actor:** Nhân viên

## Điều kiện trước

- Mini-app Hoàn ứng chi phí đang mở (UC-02).
- Nhân viên đã được gán phòng.

## Luồng chính

1. Nhân viên bấm tạo đơn.
2. Nhân viên chụp hoá đơn (UC-03), nhập ngày hoá đơn, số tiền và lý do.
3. Nhân viên bấm gửi.
4. Máy chủ lưu đơn kiểm dữ liệu, lưu phòng của người gửi và chuyển đơn sang "chờ quản lý". Người duyệt nhận một thông báo.
5. Nhân viên thấy đơn trong danh sách và theo dõi trạng thái.

## Luồng thay thế

- **A1.** Từ chối quyền camera: nhân viên nhập tay và gửi đơn không có ảnh.
- **A2.** Huỷ đơn: khi đơn còn "chờ quản lý", nhân viên huỷ được. Muốn sửa thì huỷ rồi gửi đơn mới.
- **A3.** Phòng không có quản lý, hoặc người gửi là quản lý: đơn chuyển cho nhóm quản lý cấp trên.
- **A4.** Nghi trùng hoá đơn: vẫn nhận đơn, người duyệt và kế toán thấy cảnh báo.
- **A5.** Vượt mức tiền tối đa: cảnh báo người gửi, vẫn cho gửi. Người duyệt thấy cảnh báo.

## Luồng lỗi

- **E1.** Mất mạng khi gửi: báo lỗi, giữ nội dung đã nhập. Gửi lại không tạo đơn thứ hai.
- **E2.** Số tiền hoặc ảnh không hợp lệ: không nhận, ghi rõ trường sai.
- **E3.** Nhân viên chưa được gán phòng: không nhận và báo liên hệ quản trị viên.
- **E4.** Không hỏi được nền tảng về phòng hoặc quản lý: không nhận và báo thử lại.
- **E5.** Không lưu được ảnh hoá đơn: không tạo đơn, giữ nội dung đã nhập và cho gửi lại.

## Kết quả

Có đúng một đơn ở "chờ quản lý", gắn với người gửi và phòng lúc gửi.

## Log

- Người gửi, phòng và thời điểm
- Mã đơn và mã gửi
- Thao tác huỷ nếu có

## Tiêu chí nghiệm thu

| Mã | Given | When | Then | Yêu cầu |
|---|---|---|---|---|
| AC-16.1 | An chụp hoá đơn, nhập ngày hoá đơn, 250.000 và lý do | An bấm gửi | Đơn ở "chờ quản lý" và hiện trong Duyệt đơn của Hoa, đủ ảnh, số tiền, lý do | FR-9.1 |
| AC-16.2 | An từ chối quyền camera | An nhập tay rồi gửi | Đơn được nhận, ghi không có ảnh | FR-9.1 |
| AC-16.3 | An bấm gửi, máy chủ đã lưu nhưng mạng rớt trước khi trả lời | An bấm gửi lại | Máy chủ có đúng một đơn, An thấy đơn đó | FR-9.8 |
| AC-16.4 | Gửi số tiền 0, -5, "abc", rồi ảnh 11 MB và một file PDF đổi tên thành a.jpg, qua mini-app và gọi thẳng API | Bấm gửi từng đơn | Cả năm bị từ chối, lỗi ghi đúng trường | FR-9.11 |
| AC-16.5 | An có một đơn "chờ quản lý" và một đơn "chờ kế toán" | An huỷ cả hai | Đơn đầu sang "đã huỷ" và biến khỏi danh sách chờ của Hoa. Đơn sau bị từ chối huỷ | FR-9.12 |
| AC-16.6 | Bình cùng phòng với An | Bình gọi thẳng API xem đơn của An | Bị từ chối | FR-9.2 |
| AC-16.7 | An gửi đơn khi thuộc phòng Kinh doanh, sau đó chuyển sang phòng Kỹ thuật | Hoa và Nam mở danh sách chờ | Hoa thấy đơn, Nam không thấy | FR-9.10 |
| AC-16.8 | Phòng Kinh doanh không có quản lý | An gửi đơn | Lan và Minh thấy đơn trong danh sách chờ | FR-9.10 |
| AC-16.9 | An gửi hoá đơn ngày 05/03, số tiền 250.000. Sau đó An gửi đơn thứ hai cùng ngày hoá đơn và số tiền, và Bình gửi một đơn dùng đúng file ảnh của An | Hoa mở đơn thứ hai của An và đơn của Bình | Cả hai đơn được nhận và có cảnh báo trùng, ghi mã đơn đầu của An | FR-9.18 |
| AC-16.10 | Mức tối đa là 5.000.000 | An gửi đơn 6.000.000 | An thấy cảnh báo và vẫn gửi được. Hoa thấy cảnh báo khi mở đơn | FR-9.21 |
| AC-16.11 | API phòng và nhóm của nền tảng đang hỏng | An gửi đơn, Hoa duyệt một đơn cũ | Cả hai bị từ chối và được báo thử lại. Trạng thái đơn cũ không đổi | FR-9.19 |
| AC-16.12 | Đơn của An có ảnh hoá đơn. Bình không được xem đơn này | Bình mở địa chỉ ảnh, lần một khi chưa đăng nhập, lần hai bằng tài khoản của mình. Hoa mở ảnh trong đơn | Bình bị từ chối cả hai lần. Hoa xem được | FR-9.23 |
| AC-16.13 | Kho ảnh đang hỏng | An gửi đơn có ảnh | Không có đơn nào được tạo. An thấy lỗi, nội dung đã nhập còn nguyên | FR-9.23 |
| AC-16.14 | Đơn của An có ảnh hoá đơn đã lưu | Người giữ tài khoản R2 tải thẳng file ảnh từ kho về máy. Hoa mở ảnh trong đơn | File tải về không mở được thành ảnh. Hoa xem được ảnh | FR-9.23 |

> [MÂU THUẪN: MT-15. SRS mục 5.1 xếp duyệt đơn và xác nhận chi vào đợt 1. RR-18 của chính SRS xếp thông báo từ máy chủ vào đợt 3, trong khi AC-17.1, AC-17.9, AC-17.10, AC-18.1, AC-18.5, AC-18.6 và bước 4 của UC-16 đòi có thông báo.]
