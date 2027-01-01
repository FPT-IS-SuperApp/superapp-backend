---
id: UC-19
context: request
requirements: [R9]
stories: [S56, S57, S60, S71]
repos: [backend, web]
---

# UC-19 Gửi đơn nghỉ phép

**Actor:** Nhân viên

## Điều kiện trước

- Mini-app Nghỉ phép đang mở (UC-02).
- Nhân viên đã được gán phòng.

## Luồng chính

1. Nhân viên chọn ngày bắt đầu, ngày kết thúc và nhập lý do.
2. Nhân viên bấm gửi.
3. Máy chủ lưu đơn kiểm dữ liệu và chuyển đơn sang "chờ duyệt". Người duyệt nhận một thông báo.
4. Nhân viên theo dõi kết quả trong danh sách.

## Luồng thay thế

- **A1.** Huỷ đơn: khi đơn còn "chờ duyệt", nhân viên huỷ được. Đơn đã duyệt thì huỷ được trước ngày bắt đầu nghỉ, người đã duyệt nhận thông báo.
- **A2.** Phòng không có quản lý, hoặc người gửi là quản lý: đơn chuyển cho nhóm quản lý cấp trên.
- **A3.** Nộp sau: ngày bắt đầu đã qua không quá 7 ngày thì vẫn nhận, người duyệt thấy chữ "nộp sau".

## Luồng lỗi

- **E1.** Ngày kết thúc trước ngày bắt đầu: báo lỗi.
- **E2.** Trùng ngày với đơn chờ duyệt hoặc đã duyệt: từ chối, ghi đơn bị trùng.
- **E3.** Mất mạng khi gửi: giữ nội dung đã nhập. Gửi lại không tạo đơn thứ hai.
- **E4.** Ngày bắt đầu đã qua hơn 7 ngày: từ chối.
- **E5.** Không hỏi được nền tảng về phòng hoặc quản lý: không nhận và báo thử lại.

## Kết quả

Có đúng một đơn ở "chờ duyệt", gắn với phòng lúc gửi.

## Log

- Người gửi, phòng và thời điểm
- Mã đơn và mã gửi
- Thao tác huỷ nếu có

## Tiêu chí nghiệm thu

| Mã | Given | When | Then | Yêu cầu |
|---|---|---|---|---|
| AC-19.1 | An chọn từ 10/02 tới 12/02 và nhập lý do | An gửi, Hoa duyệt | Đơn đi từ "chờ duyệt" sang "đã duyệt". Mini-app không xin quyền camera | FR-9.7, FR-9.3 |
| AC-19.2 | An chọn ngày kết thúc trước ngày bắt đầu | An bấm gửi | Không gửi được, báo lỗi ngày | FR-9.7 |
| AC-19.3 | An có đơn 10/02 tới 12/02 đã duyệt và một đơn 20/02 đã huỷ | An gửi đơn 12/02 tới 13/02, rồi đơn 20/02 | Đơn đầu bị từ chối, ghi đơn trùng. Đơn sau được nhận | FR-9.13 |
| AC-19.4 | An có một đơn "chờ duyệt" | An huỷ | Đơn sang "đã huỷ", Hoa không còn thấy | FR-9.12 |
| AC-19.5 | Hôm nay là 19/03. An có đơn đã duyệt từ 20/03 tới 21/03 và đơn đã duyệt ngày 19/03 | An huỷ cả hai | Đơn đầu sang "đã huỷ", Hoa nhận một thông báo. Đơn sau bị từ chối huỷ | FR-9.16 |
| AC-19.6 | Hôm nay là 10/03 | An gửi đơn nghỉ ngày 03/03, rồi đơn nghỉ ngày 02/03 | Đơn đầu được nhận, Hoa thấy chữ "nộp sau". Đơn sau bị từ chối | FR-9.20 |
