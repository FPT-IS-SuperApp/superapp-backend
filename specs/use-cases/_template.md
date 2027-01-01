---
id: UC-00
context: catalog
requirements: [R0]
stories: [S0]
repos: [backend]
---

# UC-00 Động từ và danh từ

**Actor:** Vai trò làm việc này

## Điều kiện trước

- Điều phải đúng trước bước 1.

## Luồng chính

1. Actor làm gì.
2. Hệ thống trả gì.

## Luồng thay thế

- **A1.** Trường hợp: hệ thống làm gì, quay lại bước nào.

## Luồng lỗi

- **E1.** Điều gì hỏng: hệ thống báo gì, dữ liệu còn nguyên không.

## Kết quả

Trạng thái của hệ thống sau khi xong.

## Log

- Ghi lại gì: ai, lúc nào, đối tượng nào.

## Tiêu chí nghiệm thu

Một AC kiểm một việc. Then phải quan sát được: trạng thái, mã lỗi, con số. Số AC không dùng lại, kể cả khi đã bỏ.

| Mã | Given | When | Then | Yêu cầu |
|---|---|---|---|---|
| AC-00.1 | Dữ liệu cụ thể có sẵn | Một thao tác | Kết quả quan sát được | FR-0.1 |
