---
id: UC-09
context: usage
requirements: [R4]
stories: [S28, S29]
repos: [backend, web]
---

# UC-09 Xem thống kê và lỗi

**Actor:** Đội phát triển, quản trị viên

## Điều kiện trước

- Người xem đã đăng nhập CMS.

## Luồng chính

1. Người xem mở trang thống kê.
2. Người xem lọc theo mini-app, phiên bản, khoảng thời gian.
3. CMS hiện số lượt mở và danh sách lỗi khớp bộ lọc.
4. Người xem mở một lỗi để xem loại, nội dung, phiên bản, thời điểm.

## Luồng thay thế

- **A1.** Đội phát triển: chỉ chọn được mini-app của đội mình.
- **A2.** Quản trị viên: chọn được mọi mini-app.

## Luồng lỗi

- **E1.** Không có dữ liệu cho bộ lọc: màn hình ghi "Chưa có dữ liệu", không hiện số 0 giả.
- **E2.** Mở thẳng số liệu của đội khác, hoặc người chỉ có vai trò người duyệt mở thống kê: từ chối.

## Kết quả

Không có dữ liệu nào thay đổi.

## Log

- Không ghi thêm

## Tiêu chí nghiệm thu

| Mã | Given | When | Then | Yêu cầu |
|---|---|---|---|---|
| AC-09.1 | X 1.0 có 3 lượt mở hôm qua, X 1.1 có 2 lượt hôm nay | Lọc X, bản 1.1, hôm nay theo giờ Việt Nam | Hiện 2 lượt | FR-4.3 |
| AC-09.2 | Bình thuộc đội Alpha, Y thuộc đội Beta | Bình gọi API số liệu của Y | Bị từ chối | FR-4.4 |
| AC-09.3 | Mini-app mẫu cố ý gây một lỗi JavaScript và một lỗi JS bridge. Một mini-app khác chưa có gói trên máy và file trên kho gói bị xoá | Mở cả hai trên máy có mạng | Trong 5 phút CMS hiện đủ 3 lỗi, đúng loại và phiên bản | FR-4.2 |
| AC-09.4 | An mở X | Đọc bản ghi lượt mở trong cơ sở dữ liệu | Chỉ có mini-app, phiên bản, thời điểm và mã sự kiện. Không có gì chỉ ra An | FR-4.5 |
| AC-09.5 | Quản trị viên mở trang thống kê, X chưa có lượt nào | Lọc X | Màn hình ghi "Chưa có dữ liệu" | FR-4.3 |
| AC-09.6 | Chi chỉ có vai trò người duyệt | Chi gọi API thống kê của X | Bị từ chối | FR-4.4 |
