---
id: R5
sheet: [YC-05, YC-06, AG-02, AG-03]
---

# R5. Pipeline và phân tích tĩnh

## Vấn đề

*Đề xuất, chưa duyệt.*

Người duyệt đọc gói bằng tay, tốn thời gian và dễ sót lỗi bảo mật hoặc lỗi khai báo quyền.

## Người hưởng lợi

*Đề xuất, chưa duyệt.*

- Người duyệt: có sẵn kết quả quét với đúng file và dòng.
- Đội phát triển: biết ngay gói sai ở đâu.

## Kết quả đo được

*Đề xuất, chưa duyệt.*

- Báo cáo có trong thời hạn của PERF-4.
- Gói sai bị loại và không ghi file ra ngoài thư mục đích (AC-05.1).
- Không file mã nào bị bỏ qua mà không báo (AC-05.22).

## Phạm vi

*Đề xuất, chưa duyệt.*

- **Gồm:** giải nén cách ly, kiểm cấu trúc và manifest, quét tĩnh, chạy lại khi hỏng.
- **Không gồm:** chạy thử mini-app để kiểm hành vi.

## Yêu cầu chức năng

| Mã | Yêu cầu | Tiêu chí nghiệm thu | Nguồn |
|---|---|---|---|
| FR-5.1 | Pipeline tự chạy khi có gói mới. | Người tải nhận kết quả “đã nhận gói” ngay, không phải chờ phân tích xong.<br>AC-04.5 | Kế hoạch |
| FR-5.2 | Pipeline giải nén trong vùng cách ly và không chạy mã trong gói. | Từ chối gói hỏng, gói quá lớn, gói có file nén bên trong, và gói có đường dẫn trỏ ra ngoài thư mục đích. Quá 20 MB thì API từ chối lúc tải lên, quá 100 MB hoặc 2.000 file sau giải nén thì pipeline từ chối. 1 MB là 1.000.000 byte.<br>AC-04.6, AC-05.1, AC-05.21 | Kế hoạch |
| FR-5.3 | Pipeline kiểm cấu trúc gói và manifest.json. | Thiếu file khai báo hoặc sai mẫu thì gói không hợp lệ, kèm tên trường bị sai.<br>AC-05.2 | Kế hoạch |
| FR-5.4 | Pipeline so quyền đã khai báo với quyền mà mã thật sự dùng. | Báo cả quyền khai báo thừa và quyền dùng mà chưa khai báo.<br>AC-05.5 | Đề bài |
| FR-5.5 | Pipeline liệt kê các địa chỉ bên ngoài mà mã gọi tới. | Báo mọi tên miền không có trong manifest.json. Địa chỉ ghép lúc chạy được ghi là không xác định.<br>AC-05.6 | Đề bài |
| FR-5.6 | Pipeline tìm API key và mật khẩu ghi cứng. | Báo đúng file và dòng. Báo cáo che giá trị thật. Gồm cả khoá gửi thông báo (FR-2.27) nằm trong gói.<br>AC-05.7, AC-05.32 | Đề bài |
| FR-5.7 | Pipeline kiểm kích thước gói. | Báo cáo ghi kích thước gói và các file lớn nhất.<br>AC-05.17 | Đề bài |
| FR-5.8 | Nếu mã, tên mini-app hoặc số phiên bản trong manifest khác với thông tin lúc tải lên, thì pipeline phải chuyển phiên bản sang "Không hợp lệ" và ghi cả hai giá trị. | AC-05.3, AC-05.20 | QD-44 |
| FR-5.9 | Khi một file JavaScript, HTML hoặc CSS có dưới 7% số ký tự là khoảng trắng, tab hoặc xuống dòng, pipeline phải tạo một phát hiện mức Cao, loại "mã không đọc được", ghi tên file. | AC-05.8 | QD-23 |
| FR-5.10 | Nếu một lượt kiểm hỏng 3 lần, thì pipeline phải chuyển phiên bản sang "Kiểm tra lỗi" và ghi bước hỏng, tên file nếu có. Một bước quét tĩnh chạy quá 10 phút tính là một lần hỏng. | AC-05.10, AC-05.22, AC-05.27 | QD-02, QD-48 |
| FR-5.11 | Khi quản trị viên chạy lại một phiên bản ở "Kiểm tra lỗi", hệ thống phải chuyển phiên bản về "Đang kiểm tra" và đếm số lần thử lại từ đầu. | AC-05.11 | QD-48 |
| FR-5.12 | Nếu manifest khai một quyền mà không có lý do, thì pipeline phải chuyển phiên bản sang "Không hợp lệ" và ghi tên quyền. | AC-05.4 | QD-37 |
| FR-5.13 | Nếu có file mã không được quét tĩnh, thì pipeline phải coi lượt quét là chưa xong và không chuyển phiên bản sang "Chờ duyệt". | AC-05.12, AC-05.22 | QD-24 |
| FR-5.14 | Nếu gói có file không phải file chữ, ảnh, font, âm thanh hoặc video, xét theo nội dung, hoặc có đuôi file không khớp nội dung, thì pipeline phải chuyển phiên bản sang "Không hợp lệ" và ghi tên file. | AC-05.18 | QD-58 |
| FR-5.15 | Khi mã nạp script từ ngoài gói hoặc tạo mã từ chuỗi, pipeline phải tạo một phát hiện mức Cao, loại remote_code. | AC-05.19 | QD-59 |
| FR-5.16 | Khi manifest khai user.profile hoặc camera cùng ít nhất một domain, pipeline phải tạo một phát hiện mức Trung bình, loại user_data_sent, ghi quyền và các domain. | AC-05.24 | QD-93 |
| FR-5.17 | Khi mã dùng API web hoặc đường dẫn để mở tính năng của máy mà không qua SDK, pipeline phải tạo một phát hiện mức Cao, loại sdk_bypass. Danh sách phải tìm là 5 đường đầu ở AC-03.11. | AC-05.25 | FR-2.1 |
| FR-5.18 | Khi mã dùng WebRTC, pipeline phải tạo một phát hiện mức Trung bình, loại unknown_address, ghi file và dòng. | AC-05.26 | Rà ngoại lệ |
