---
id: UC-18
context: request
requirements: [R9]
stories: [S54, S55, S60, S74, S76]
repos: [backend, web]
---

# UC-18 Xác nhận đã chi

**Actor:** Kế toán

## Điều kiện trước

- Người này thuộc nhóm kế toán.
- Có đơn hoàn ứng ở "chờ kế toán".

## Luồng chính

1. Kế toán mở phần xác nhận trong mini-app Hoàn ứng chi phí.
2. Kế toán kiểm hoá đơn.
3. Kế toán xác nhận đã chi.
4. Đơn chuyển sang "đã chi". Người gửi nhận một thông báo.

## Luồng thay thế

- **A1.** Hoá đơn sai: kế toán từ chối kèm lý do. Đơn chuyển sang "bị từ chối".
- **A2.** Bấm nhầm "đã chi": một kế toán khác mở lại đơn kèm lý do. Đơn về "chờ kế toán".

## Luồng lỗi

- **E1.** Đơn của chính kế toán: API từ chối, một kế toán khác xử lý.
- **E2.** Đơn chưa được duyệt: từ chối.
- **E3.** Kế toán khác đã xử lý: báo đơn đã được xử lý.

## Kết quả

Đơn được đóng. Hệ thống chỉ ghi nhận, không chuyển tiền.

## Log

- Người xác nhận và thời điểm
- Quyết định và lý do
- Người mở lại và lý do nếu có

## Tiêu chí nghiệm thu

| Mã | Given | When | Then | Yêu cầu |
|---|---|---|---|---|
| AC-18.1 | Đơn của An đang "chờ kế toán" | Thu xác nhận đã chi | Đơn sang "đã chi", An nhận một thông báo | FR-9.4, FR-9.5 |
| AC-18.2 | Đơn của An còn "chờ quản lý" | Thu gọi thẳng API xác nhận đã chi | Bị từ chối, trạng thái không đổi | FR-9.4, FR-9.2 |
| AC-18.3 | Thu là kế toán và có một đơn "chờ kế toán" | Thu rồi Vy xác nhận | Thu bị từ chối, Vy xác nhận được | FR-9.6 |
| AC-18.4 | Thu và Vy cùng mở một đơn | Cả hai cùng bấm xác nhận | Một thao tác thành công, thao tác kia báo đã được xử lý | FR-9.9 |
| AC-18.5 | Thu và Vy đã đồng ý nhận thông báo | Hoa duyệt đơn hoàn ứng của An | Thu và Vy mỗi người nhận đúng một thông báo | FR-9.14 |
| AC-18.6 | Thu vừa bấm nhầm "đã chi" cho đơn của An | Thu mở lại đơn, rồi Vy mở lại không ghi lý do, rồi Vy mở lại có lý do | Hai lần đầu bị từ chối. Lần ba đơn về "chờ kế toán", An nhận một thông báo, lịch sử còn lần xác nhận của Thu | FR-9.17 |

> [MÂU THUẪN: MT-4. SRS xếp cả gửi, duyệt và xác nhận chi vào đợt 1. QD-79 chỉ làm gửi và theo dõi đơn trước 31/03/2027.]

> [MÂU THUẪN: MT-15. SRS mục 5.1 xếp duyệt đơn và xác nhận chi vào đợt 1. RR-18 của chính SRS xếp thông báo từ máy chủ vào đợt 3, trong khi AC-17.1, AC-17.9, AC-17.10, AC-18.1, AC-18.5, AC-18.6 và bước 4 của UC-16 đòi có thông báo.]
