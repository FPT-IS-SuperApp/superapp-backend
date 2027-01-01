---
id: UC-10
context: review
requirements: [R8]
stories: [S48, S49, S50]
repos: [backend]
---

# UC-10 Đo độ chính xác của AI Agent

**Actor:** Nhóm dự án

## Điều kiện trước

- Bộ mẫu 24 gói có đáp án: 18 gói có lỗi, 6 gói sạch, 60 lỗi.
- 8 gói với 20 lỗi được giữ riêng. Người làm AI Agent chưa xem.
- Cấu hình cần đo đã được ghi lại: model, câu lệnh, bộ luật quét.

## Luồng chính

1. Nhóm chạy cách 1, chỉ công cụ quét, trên phần cần đo.
2. Nhóm chạy cách 2, chỉ AI, 3 lần. AI không nhận kết quả quét và mã không bị che.
3. Nhóm chạy cách 3, cả hai kết hợp như luồng thật, 3 lần.
4. Nhóm khớp kết quả với đáp án theo luật ở FR-8.5.
5. Nhóm lập bảng: số lỗi phát hiện đúng, bỏ sót, báo nhầm, có số tổng và số theo loại lỗi.
6. Nhóm gộp 3 lần chạy và so với ngưỡng ở FR-8.7.

## Luồng thay thế

- **A1.** Đo khi chỉnh AI: dùng 16 gói để chỉnh. Đo bao nhiêu lần cũng được. Ngưỡng ở FR-8.7 được chỉnh một lần sau lần đo đầu, trước khi mở phần giữ riêng (QD-34).
- **A2.** Lần đo cuối: mở 8 gói giữ riêng đúng một lần, sau khi cấu hình đã khoá.
- **A3.** Có phát hiện đúng mà đáp án thiếu: hai người xác nhận, gán mã loại, thêm vào đáp án, tính lại cả ba cách. Không loại nào hợp thì bỏ phát hiện đó khỏi phép tính.

## Luồng lỗi

- **E1.** Một gói mẫu chạy lỗi: ghi "chưa kiểm được". Mọi lỗi cài trong gói đó tính là bỏ sót.
- **E2.** Không đạt ngưỡng ở lần đo cuối: báo cáo ghi "không đạt" kèm số thật. Không chỉnh rồi đo lại trên cùng 8 gói.

## Kết quả

Có bảng kết quả của ba cách, cấu hình đã dùng và kết luận đạt hoặc không đạt.

## Log

- Model, câu lệnh và bộ luật quét
- Kết quả từng lần đo

## Tiêu chí nghiệm thu

| Mã | Given | When | Then | Yêu cầu |
|---|---|---|---|---|
| AC-10.1 | Đáp án: bí mật ghi cứng ở app.js dòng 40 | Kết quả báo cùng loại ở app.js dòng 45, và ở dòng 46 trong một lần khác | Dòng 45 tính đúng. Dòng 46 tính là một báo nhầm và một bỏ sót | FR-8.5 |
| AC-10.2 | Đáp án có một lỗi ở app.js dòng 40 | Kết quả báo lỗi đó hai lần ở dòng 40 và 42 | Tính một phát hiện đúng, không có báo nhầm | FR-8.5 |
| AC-10.3 | Đáp án: khai thừa quyền camera trong manifest | Kết quả báo khai thừa camera ở dòng khác | Tính đúng, không so dòng | FR-8.5 |
| AC-10.4 | Phần giữ riêng có 20 lỗi, 10 lỗi mức Cao. Ba lần chạy bản kết hợp tìm đúng 14, 15, 16 lỗi, trong đó 8 lỗi mức Cao mỗi lần, và đưa ra 23, 24, 25 cảnh báo. "Chỉ AI" tìm đúng 12 lỗi mỗi lần, "chỉ công cụ quét" tìm đúng 9 | Tính kết quả | Mức Cao 24/30 = 80%. Tổng 45/60 = 75%. Cảnh báo đúng 45/72 = 62,5%. AI hơn công cụ quét. Kết luận: đạt. Bảng ghi trung bình bỏ sót 5, báo nhầm 9, và số theo từng mã loại | FR-8.7, FR-8.3 |
| AC-10.5 | Trước lần đo cuối | Hỏi quyền đọc của thư mục 8 gói giữ riêng | Huy, Linh, Phúc không có quyền đọc | FR-8.6 |
| AC-10.6 | Đã đo xong | Mở bảng kết quả | Có đủ ba cách cho từng gói. Hai cách có AI ghi kết quả thấp nhất, cao nhất, trung bình của 3 lần | FR-8.2, FR-8.4 |
| AC-10.7 | Bộ mẫu đã giao | Đếm | 24 gói, 6 gói sạch, 60 lỗi. Phần giữ riêng có 8 gói, 20 lỗi, có cả gói sạch và lỗi mức Cao, ghi rõ số lượng trong đáp án. Mỗi lỗi có mã loại, mức độ, file và dòng, hoặc tên quyền, domain | FR-8.1 |
| AC-10.8 | Như AC-10.4, nhưng mỗi lần tìm đúng 14 lỗi và đưa ra 18, 23, 30 cảnh báo | Tính kết quả | Tổng 42/60 = 70%. Cảnh báo đúng 42/71 = 59,2%. Kết luận: không đạt | FR-8.7 |
| AC-10.9 | AI báo ba phát hiện ngoài đáp án: một lỗi thật mang mã other gán lại được thành hardcoded_secret, một lỗi thật không gán được, một user_data_sent | Tính kết quả | Lỗi thứ nhất vào đáp án và tính đúng. Hai phát hiện sau không tính là đúng, cũng không tính là báo nhầm | FR-8.5 |
| AC-10.10 | Kết quả đo có 6 gói sạch | Mở bảng kết quả | Có dòng riêng ghi số báo nhầm trên các gói sạch, cho cả ba cách | FR-8.3 |

> [MÂU THUẪN: MT-5. SRS ghi năm điểm này là phương án đã chọn: Android, Keycloak, LLM bên ngoài, bộ mẫu tự làm, hạn 30/04/2027. QD-36 và QD-01 nói M1 đến M5 còn chờ mentor và không có mặc định. Riêng việc giữ Keycloak đã chốt ở QD-75, M2 chỉ còn hỏi có nối SSO công ty không.]
