---
id: UC-08
context: release
requirements: [R1, R3]
stories: [S7, S24, S25]
repos: [backend, web, mobile]
---

# UC-08 Thu hồi, gỡ phát hành hoặc quay lại bản cũ

**Actor:** Quản trị viên

## Điều kiện trước

- Phiên bản ở "Đang phát hành" hoặc "Đã duyệt".

## Luồng chính

1. Quản trị viên chọn phiên bản đang phát hành.
2. Quản trị viên bấm thu hồi và ghi lý do.
3. Hệ thống chuyển phiên bản sang "Đã thu hồi".
4. Mini-app biến mất khỏi danh sách của người dùng.
5. App chủ đóng mini-app đang mở theo UC-02 (E1, A3, A4).

## Luồng thay thế

- **A1.** Thu hồi bản đang "Đã duyệt": phiên bản sang "Đã thu hồi" và không phát hành lại được. Bản đang phát hành không bị ảnh hưởng.
- **A2.** Gỡ phát hành: dùng khi tạm ngừng mà không phải do lỗi. Phiên bản về "Đã duyệt". Người đang mở thì dùng nốt.
- **A3.** Quay lại bản cũ: sau khi thu hồi, quản trị viên phát hành một bản cũ theo UC-07 (A2).

## Luồng lỗi

- **E1.** Thiếu lý do hoặc lý do dưới 10 ký tự: từ chối.
- **E2.** Phiên bản đã ở "Đã thu hồi": từ chối. Thu hồi không đảo ngược được.

## Kết quả

Phiên bản bị thu hồi không mở, không phát hành lại được. Lý do nằm trong lịch sử phiên bản, không hiện cho người dùng app.

## Log

- Người thao tác và thời điểm
- Phiên bản và lý do

## Tiêu chí nghiệm thu

| Mã | Given | When | Then | Yêu cầu |
|---|---|---|---|---|
| AC-08.1 | X 1.0 đang phát hành và đang mở trên máy của An, không có bản nào khác | Thu hồi 1.0 với lý do "Lộ API key của đối tác" | X biến mất khỏi danh sách. CMS hiện lý do. App chỉ báo "Mini-app đã bị thu hồi" | FR-3.6 |
| AC-08.2 | X 1.1 đang phát hành, 1.0 "Đã duyệt" | Thu hồi 1.0, rồi thử phát hành 1.0 | Thu hồi thành công, 1.1 vẫn chạy. Phát hành 1.0 bị từ chối | FR-3.6, FR-3.10 |
| AC-08.3 | X 1.1 đang phát hành và đang mở trên máy của An | Gỡ phát hành 1.1 với lý do hợp lệ | 1.1 về "Đã duyệt". Mini-app của An chạy tiếp quá 65 giây. An đóng rồi về danh sách thì không thấy X | FR-3.9, FR-1.15 |
| AC-08.4 | X 1.0 "Đã thu hồi" | Gọi API duyệt, phát hành, gỡ, rút, kiểm lại, thu hồi | Cả 6 bị từ chối | FR-3.10 |
| AC-08.5 | X 1.1 đang phát hành | Thu hồi với lý do trống, rồi gỡ phát hành với lý do trống | Cả hai bị từ chối, 1.1 vẫn chạy | FR-3.6, FR-3.9 |
| AC-08.6 | X 1.1 vừa bị thu hồi, 1.0 "Đã duyệt" | Phát hành 1.0 | Người dùng mở X thì chạy 1.0 | FR-3.4 |
| AC-08.7 | Dung mở trang thu hồi X 1.1. Trong lúc đó Giang đổi nhóm của X 1.1 | Dung bấm thu hồi với lý do hợp lệ | Thu hồi thành công | FR-3.17, FR-3.6 |
| AC-08.8 | Màn hình của An còn danh sách cũ có X. X vừa bị gỡ phát hành, không có bản nào khác | An bấm X | X không mở, app báo tạm ngừng, X biến khỏi danh sách | FR-1.8, FR-3.9 |
