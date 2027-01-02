---
id: R4
sheet: [YC-04, BE-05, BE-06]
---

# R4. Thống kê và giám sát lỗi

## Vấn đề

*Đề xuất, chưa duyệt.*

Sau khi phát hành, đội phát triển không biết mini-app có ai dùng và có lỗi gì.

## Người hưởng lợi

*Đề xuất, chưa duyệt.*

- Đội phát triển: thấy lượt mở và lỗi của mini-app mình.
- Quản trị viên: thấy số liệu của mọi mini-app.

## Kết quả đo được

*Đề xuất, chưa duyệt.*

- Số lượt trên CMS khớp số lần mở thật (AC-02.10).
- Lỗi cố ý gây ra hiện đúng loại và phiên bản (AC-09.3).

## Phạm vi

*Đề xuất, chưa duyệt.*

- **Gồm:** lượt mở, lỗi JavaScript, lỗi tải gói, lỗi JS bridge.
- **Không gồm:** đếm số người dùng khác nhau, vì không lưu người mở (QD-28).

## Yêu cầu chức năng

| Mã | Yêu cầu | Tiêu chí nghiệm thu | Nguồn |
|---|---|---|---|
| FR-4.1 | App ghi lượt mở theo mini-app và phiên bản. | Mở mini-app 5 lần thì CMS tăng đúng 5 lượt cho đúng phiên bản.<br>AC-02.10 | Kế hoạch |
| FR-4.2 | App ghi lỗi JavaScript không được xử lý, lỗi tải gói và lỗi gọi JS bridge. | Mini-app mẫu cố ý gây lỗi, CMS hiện lỗi đó cùng phiên bản.<br>AC-03.8, AC-09.3 | Kế hoạch |
| FR-4.3 | CMS lọc lượt dùng và lỗi theo mini-app, phiên bản, thời gian. | Tổng trên màn hình khớp với dữ liệu gốc cho cùng bộ lọc.<br>AC-09.1, AC-09.5 | Kế hoạch |
| FR-4.4 | Đội phát triển chỉ xem số liệu của mini-app mình. Quản trị viên xem tất cả. | Đội A mở số liệu của đội B thì bị từ chối.<br>AC-09.2, AC-09.6 | Đề xuất |
| FR-4.5 | Khi ghi một lượt mở, hệ thống phải chỉ lưu mini-app, phiên bản, thời điểm và mã sự kiện, không lưu người mở. | AC-09.4 | QD-28, QD-54 |
