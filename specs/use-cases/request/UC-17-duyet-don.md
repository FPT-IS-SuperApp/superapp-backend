---
id: UC-17
context: request
requirements: [R9]
stories: [S53, S55, S58, S59, S60, S74, S75]
repos: [backend, web]
---

# UC-17 Duyệt đơn

**Actor:** Quản lý, Quản lý cấp trên

## Điều kiện trước

- Mini-app Duyệt đơn đang mở (UC-02).
- Có đơn đang chờ mà người này được duyệt.

## Luồng chính

1. Người duyệt mở danh sách đơn đang chờ.
2. Người duyệt mở một đơn, xem ảnh hoá đơn hoặc ngày nghỉ.
3. Người duyệt bấm duyệt.
4. Đơn hoàn ứng chuyển sang "chờ kế toán". Đơn nghỉ phép chuyển sang "đã duyệt".
5. Người gửi nhận một thông báo.

## Luồng thay thế

- **A1.** Từ chối: người duyệt ghi lý do. Đơn chuyển sang "bị từ chối".
- **A2.** Đơn của quản lý: chỉ nhóm quản lý cấp trên thấy và duyệt.
- **A3.** Đơn của người trong nhóm quản lý cấp trên: một thành viên khác của nhóm duyệt.
- **A4.** Đơn chờ quản lý đủ 3 ngày làm việc: hệ thống nhắc quản lý, nhóm quản lý cấp trên thấy và duyệt được đơn.
- **A5.** Tài khoản người gửi bị khoá: vẫn xử lý đơn, không gửi thông báo cho người gửi.

## Luồng lỗi

- **E1.** Từ chối mà thiếu lý do: không nhận.
- **E2.** Đơn của phòng khác hoặc của chính mình: API từ chối.
- **E3.** Người khác đã xử lý, hoặc người gửi đã huỷ: báo đơn đã được xử lý và tải lại danh sách.
- **E4.** Không hỏi được nền tảng ai là quản lý: từ chối và báo thử lại.

## Kết quả

Đơn có trạng thái mới. Lịch sử có người duyệt, thời điểm, quyết định và lý do.

## Log

- Người duyệt và thời điểm
- Quyết định và lý do

## Tiêu chí nghiệm thu

| Mã | Given | When | Then | Yêu cầu |
|---|---|---|---|---|
| AC-17.1 | Đơn hoàn ứng của An đang "chờ quản lý" | Hoa duyệt | Đơn sang "chờ kế toán". An nhận đúng một thông báo, không có số tiền | FR-9.3, FR-9.5 |
| AC-17.2 | Như trên | Hoa từ chối với lý do trống, rồi với lý do đầy đủ | Lần đầu không được nhận. Lần hai đơn sang "bị từ chối", An thấy lý do | FR-9.3, FR-9.2 |
| AC-17.3 | Nam là quản lý phòng Kỹ thuật | Nam gọi thẳng API xem và duyệt đơn của An | Cả hai bị từ chối | FR-9.3 |
| AC-17.4 | Hoa gửi một đơn. Phòng Kinh doanh có quản lý thứ hai là Tú | Hoa, Tú rồi Lan duyệt đơn đó | Hoa và Tú bị từ chối, Lan duyệt được | FR-9.3, FR-9.6 |
| AC-17.5 | Lan thuộc nhóm quản lý cấp trên và gửi một đơn | Lan rồi Minh duyệt | Lan bị từ chối, Minh duyệt được | FR-9.6 |
| AC-17.6 | Hoa và Tú cùng mở một đơn của An | Hoa duyệt, sau đó Tú từ chối | Thao tác của Tú bị từ chối, Tú thấy "đơn đã được xử lý" | FR-9.9 |
| AC-17.7 | Dịch vụ gửi thông báo đang hỏng | Hoa duyệt đơn của An | Đơn vẫn đổi trạng thái | FR-9.5 |
| AC-17.8 | An không thuộc nhóm quản lý nào | An xem danh sách mini-app | Không có Duyệt đơn | FR-9.3, FR-1.3 |
| AC-17.9 | Phòng Kinh doanh có hai quản lý là Hoa và Tú, cả hai đã đồng ý nhận thông báo | An gửi một đơn | Hoa và Tú mỗi người nhận đúng một thông báo, không có số tiền | FR-9.14 |
| AC-17.10 | An gửi đơn hôm thứ Hai. Hoa chưa xử lý | Tới thứ Sáu cùng tuần | Hoa được nhắc đúng một lần. Lan và Minh nhận thông báo, thấy đơn và duyệt được | FR-9.15 |
| AC-17.11 | Đơn của An đang "chờ quản lý" | Tài khoản của An bị khoá, rồi Hoa duyệt | Đơn sang "chờ kế toán", An không nhận thông báo | FR-9.22, FR-2.28 |

> [MÂU THUẪN: MT-4. SRS xếp cả gửi, duyệt và xác nhận chi vào đợt 1. QD-79 chỉ làm gửi và theo dõi đơn trước 31/03/2027.]

> [MÂU THUẪN: MT-15. SRS mục 5.1 xếp duyệt đơn và xác nhận chi vào đợt 1. RR-18 của chính SRS xếp thông báo từ máy chủ vào đợt 3, trong khi AC-17.1, AC-17.9, AC-17.10, AC-18.1, AC-18.5, AC-18.6 và bước 4 của UC-16 đòi có thông báo.]
