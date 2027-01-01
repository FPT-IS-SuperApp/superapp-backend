---
id: R8
sheet: [AG-01, AG-07]
---

# R8. Đo độ chính xác

## Vấn đề

*Đề xuất, chưa duyệt.*

Nhóm chưa có số liệu để nói AI Agent tìm lỗi tốt tới đâu, và có hơn công cụ quét không.

## Người hưởng lợi

*Đề xuất, chưa duyệt.*

- Nhóm dự án và mentor: có con số để quyết định dùng AI tới mức nào.
- Người duyệt: biết AI hay sót loại lỗi nào.

## Kết quả đo được

*Đề xuất, chưa duyệt.*

- Kết luận đạt hoặc không đạt theo ngưỡng ở FR-8.7.
- Có đủ kết quả của ba cách cho từng gói (AC-10.6).

## Phạm vi

*Đề xuất, chưa duyệt.*

- **Gồm:** bộ mẫu có đáp án, ba cách đo, luật khớp kết quả.
- **Không gồm:** đo trên mini-app thật của các đội.

## Yêu cầu chức năng

| Mã | Yêu cầu | Tiêu chí nghiệm thu | Nguồn |
|---|---|---|---|
| FR-8.1 | Có bộ mini-app mẫu cài sẵn lỗi, kèm đáp án. | Đáp án ghi loại lỗi và vị trí. Bộ mẫu có cả gói không lỗi. Một phần được giữ riêng cho lần đo cuối. Bộ mẫu chỉ dùng key giả.<br>AC-10.7 | Đề bài, phần giữ riêng là đề xuất |
| FR-8.2 | Đo ba cách trên cùng bộ mẫu: chỉ công cụ quét, chỉ AI Agent, và cả hai kết hợp. | Có kết quả của từng cách cho từng gói. Cách "chỉ AI" không nhận kết quả quét và mã không bị che.<br>AC-10.6 | Đề bài, phần tách ba cách là đề xuất |
| FR-8.3 | Bảng kết quả đếm số lỗi phát hiện đúng, bỏ sót và báo nhầm. | Có số tổng và số theo từng loại lỗi. Có số báo nhầm trên các gói không lỗi.<br>AC-10.4, AC-10.10 | Kế hoạch |
| FR-8.4 | Đo AI Agent ít nhất ba lần trên cùng cấu hình. | Báo cáo ghi kết quả thấp nhất, cao nhất và trung bình.<br>AC-10.6 | Đề xuất |
| FR-8.5 | Khi khớp kết quả với đáp án, nhóm phải tính là phát hiện đúng nếu cùng mã loại ở mục 6.3, cùng file và lệch không quá 5 dòng. Lỗi manifest so loại lỗi và tên quyền hoặc domain. Mỗi lỗi trong đáp án khớp một lần, báo trùng thì gộp. Không tính user_data_sent. Phát hiện đúng mang mã other thì hai người gán lại mã, không gán được thì không tính. | AC-10.1, AC-10.2, AC-10.3, AC-10.9 | QD-30, QD-86 |
| FR-8.6 | Trước lần đo cuối, người làm AI Agent phải không đọc được phần giữ riêng. | AC-10.5 | QD-32 |
| FR-8.7 | Bản kết hợp đạt khi, gộp 3 lần chạy trên phần giữ riêng, tìm được ít nhất 80% lỗi mức Cao và 70% tổng số lỗi, và ít nhất 60% cảnh báo là đúng. Mỗi tỷ lệ là tổng số đúng của 3 lần chia cho tổng số lỗi, hoặc tổng số cảnh báo, của 3 lần. Cũng trên phần đó, trung bình số lỗi đúng của "chỉ AI" phải lớn hơn của "chỉ công cụ quét". | AC-10.4, AC-10.8 | QD-34, QD-51 |

> [MÂU THUẪN: MT-5. SRS ghi năm điểm này là phương án đã chọn: Android, Keycloak, LLM bên ngoài, bộ mẫu tự làm, hạn 30/04/2027. QD-36 và QD-01 nói M1 đến M5 còn chờ mentor và không có mặc định. Riêng việc giữ Keycloak đã chốt ở QD-75, M2 chỉ còn hỏi có nối SSO công ty không.]
