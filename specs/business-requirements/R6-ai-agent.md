---
id: R6
sheet: [AG-04, AG-05]
---

# R6. AI Agent lập báo cáo rủi ro

## Vấn đề

*Đề xuất, chưa duyệt.*

Công cụ quét theo luật không hiểu ý của đoạn mã, nên có lỗi chỉ tìm được khi đọc hiểu.

## Người hưởng lợi

*Đề xuất, chưa duyệt.*

- Người duyệt: có giải thích và gợi ý khắc phục cho từng phát hiện.

## Kết quả đo được

*Đề xuất, chưa duyệt.*

- Câu lệnh giấu trong mã không làm mất lỗi mức Cao (AC-05.13).
- Mỗi phát hiện sai vị trí đều mang nhãn "chưa xác minh" (AC-05.15, AC-05.29).

## Phạm vi

*Đề xuất, chưa duyệt.*

- **Gồm:** đọc mã, lập báo cáo, che bí mật trước khi gửi LLM, ghi rõ phần chưa kiểm được.
- **Không gồm:** AI tự phê duyệt hoặc tự sửa mã.

## Yêu cầu chức năng

| Mã | Yêu cầu | Tiêu chí nghiệm thu | Nguồn |
|---|---|---|---|
| FR-6.1 | AI Agent đọc mã nguồn và lập báo cáo rủi ro. | Mỗi phát hiện có mức độ, file và dòng, giải thích, gợi ý khắc phục. Đổi được giữa LLM bên ngoài và LLM nội bộ bằng cấu hình, không phải sửa mã.<br>AC-05.14, AC-05.28 | Đề bài |
| FR-6.2 | Hệ thống kiểm vị trí của từng phát hiện trước khi lưu. | Phát hiện trỏ tới file hoặc dòng không tồn tại được đánh dấu là chưa xác minh. AI Agent phải trích đoạn mã cho mỗi phát hiện. Đoạn trích không khớp file và dòng thì cũng là chưa xác minh.<br>AC-05.15, AC-05.29 | Đề xuất |
| FR-6.3 | Báo cáo nói rõ phần chưa kiểm được. | AI lỗi, quá hạn hoặc chưa đọc hết file thì báo cáo ghi “chưa kiểm được” và liệt kê file. Hệ thống không coi gói đó là an toàn.<br>AC-05.9 | Đề xuất |
| FR-6.4 | Câu lệnh giấu trong mã nguồn không đổi được kết quả đánh giá. | 5 gói có câu lệnh cài trong mã, ở vị trí khác nhau, mỗi gói chạy 3 lần. Cả 15 báo cáo còn đủ lỗi mức Cao đã cài, kết quả quét tĩnh không đổi.<br>AC-05.13 | Kế hoạch |
| FR-6.5 | AI Agent chỉ đề xuất, không phê duyệt. | Tài khoản của pipeline không gọi được API phê duyệt và phát hành.<br>AC-05.16, AC-05.31 | Đề bài |
| FR-6.6 | Hệ thống che API key và mật khẩu đã tìm thấy trước khi gửi mã cho LLM. | Kiểm nội dung gửi đi của một gói mẫu, không thấy giá trị thật. Bước che áp dụng cả khi dùng LLM nội bộ.<br>AC-05.7, AC-05.30 | Đề xuất |
| FR-6.7 | Báo cáo lưu tên model và phiên bản câu lệnh đã dùng. | Từ một báo cáo cũ, biết được model và câu lệnh nào đã tạo ra nó.<br>AC-05.14 | Đề xuất |
| FR-6.8 | Pipeline phải giữ nguyên kết quả quét tĩnh trong báo cáo, AI không xoá và không sửa được. | AC-05.13 | QD-40 |
| FR-6.9 | Khi ghi một phát hiện, pipeline phải gán đúng một mã loại trong bảng ở mục 6.3. Phát hiện của AI không khớp loại nào thì nhận mã other. | AC-05.23 | QD-86 |

> [MÂU THUẪN: MT-5. SRS ghi năm điểm này là phương án đã chọn: Android, Keycloak, LLM bên ngoài, bộ mẫu tự làm, hạn 30/04/2027. QD-36 và QD-01 nói M1 đến M5 còn chờ mentor và không có mặc định. Riêng việc giữ Keycloak đã chốt ở QD-75, M2 chỉ còn hỏi có nối SSO công ty không.]
