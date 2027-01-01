---
id: UC-14
context: identity
requirements: [R3]
stories: [S26]
repos: [backend, web]
---

# UC-14 Xem nhật ký

**Actor:** Quản trị viên

## Điều kiện trước

- Người xem có vai trò quản trị viên.

## Luồng chính

1. Quản trị viên mở nhật ký thao tác.
2. Quản trị viên lọc theo người làm, thời gian, đối tượng.
3. CMS hiện các dòng khớp bộ lọc, mới nhất trước.

## Luồng thay thế

- **A1.** Xem chi tiết một dòng: CMS hiện giá trị cũ và mới nếu có.

## Luồng lỗi

- **E1.** Không có dòng nào khớp: màn hình ghi "Chưa có dữ liệu".
- **E2.** Sai vai trò: từ chối.

## Kết quả

Không có dữ liệu nào thay đổi.

## Log

- Không ghi thêm. Nhật ký chỉ đọc trên CMS

## Tiêu chí nghiệm thu

| Mã | Given | When | Then | Yêu cầu |
|---|---|---|---|---|
| AC-14.1 | Nhật ký có 3 dòng của Dung hôm qua và 2 dòng của Giang hôm nay | Dung lọc theo Giang, hôm nay | Hiện đúng 2 dòng, đủ người làm, thời điểm, đối tượng | FR-3.8 |
| AC-14.2 | Bình chỉ có vai trò đội phát triển | Bình mở đường dẫn trang nhật ký | Bị từ chối | FR-3.8, FR-3.1 |
