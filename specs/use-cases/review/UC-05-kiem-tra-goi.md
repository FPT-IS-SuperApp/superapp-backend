---
id: UC-05
context: review
requirements: [R5, R6]
stories: [S30, S31, S32, S33, S34, S35, S36, S37, S38, S39, S40, S41, S42, S64, S65]
repos: [backend]
---

# UC-05 Kiểm tra gói

**Actor:** Hệ thống (pipeline). Quản trị viên ở nhánh A4.

## Điều kiện trước

- Có phiên bản ở "Đang kiểm tra".

## Luồng chính

1. Pipeline giải nén gói trong vùng cách ly. Không chạy mã trong gói ở bất kỳ bước nào.
2. Pipeline kiểm cấu trúc, giới hạn, loại file và manifest.
3. Pipeline quét tĩnh: quyền, domain, bí mật ghi cứng, kích thước, file đã minify, mã nạp từ ngoài gói.
4. Pipeline che các bí mật đã tìm thấy.
5. AI Agent đọc mã đã che và kết quả quét, trả các phát hiện.
6. Pipeline kiểm vị trí từng phát hiện của AI. Vị trí không có thật thì đánh dấu "chưa xác minh".
7. Pipeline ghi báo cáo và chuyển phiên bản sang "Chờ duyệt".

## Luồng thay thế

- **A1.** File đã minify: mỗi file thành một phát hiện mức Cao, loại "mã không đọc được".
- **A2.** AI lỗi, trả sai mẫu, bước AI quá 15 phút gồm các lần thử lại, hoặc chưa đọc hết: báo cáo ghi "chưa kiểm được" và liệt kê file. Phiên bản vẫn sang "Chờ duyệt".
- **A3.** Kiểm lại (UC-06, A2): chạy lại từ bước 1, ghi báo cáo mới, giữ báo cáo cũ.
- **A4.** Chạy lại sau khi hỏng: quản trị viên bấm chạy lại một phiên bản "Kiểm tra lỗi". Số lần thử đếm lại từ đầu.

## Luồng lỗi

- **E1.** Gói sai: hỏng, quá giới hạn, có đường dẫn ra ngoài thư mục đích, có loại file không cho phép, manifest thiếu hoặc sai, quyền thiếu lý do, mã, tên hoặc số phiên bản lệch với lúc tải lên. Phiên bản sang "Không hợp lệ", ghi rõ từng lỗi.
- **E2.** Quét tĩnh hỏng, có file không quét được, quá 10 phút, hoặc worker dừng: chạy lại. Hỏng 3 lần thì sang "Kiểm tra lỗi", ghi bước hỏng và tên file nếu có.
- **E3.** Phiên bản bị rút giữa chừng: pipeline dừng, không ghi báo cáo.

## Kết quả

Phiên bản ở đúng một trong ba trạng thái "Chờ duyệt", "Không hợp lệ", "Kiểm tra lỗi", hoặc đã bị rút.

## Log

- Trạng thái mới và thời điểm
- Tên model và phiên bản câu lệnh
- File chưa kiểm được, bước hỏng nếu có

## Tiêu chí nghiệm thu

| Mã | Given | When | Then | Yêu cầu |
|---|---|---|---|---|
| AC-05.1 | Năm gói: zip hỏng, giải nén ra 101 MB, có 2.001 file, có file tên ../../a.js, có một file .zip bên trong | Pipeline kiểm từng gói | Cả năm sang "Không hợp lệ" với năm lý do khác nhau, không file nào ghi ra ngoài thư mục đích | FR-5.2 |
| AC-05.2 | Manifest thiếu trường entry | Pipeline kiểm | "Không hợp lệ", lỗi ghi tên trường entry | FR-5.3 |
| AC-05.3 | Người nộp nhập số 1.2.0, manifest ghi 1.1.9 | Pipeline kiểm | "Không hợp lệ", lỗi ghi cả hai số | FR-5.8 |
| AC-05.4 | Manifest khai quyền camera nhưng không có lý do | Pipeline kiểm | "Không hợp lệ", lỗi ghi tên quyền | FR-5.12 |
| AC-05.5 | Mã gọi hàm camera của SDK mà không khai, khai thông báo mà không dùng | Pipeline kiểm | Báo cáo có hai phát hiện mức Trung bình: thiếu khai camera, khai thừa thông báo | FR-5.4 |
| AC-05.6 | Mã gọi api.la.com không có trong domains, và một địa chỉ ghép lúc chạy | Pipeline kiểm | Báo cáo có hai phát hiện mức Trung bình: api.la.com chưa khai và một địa chỉ "không xác định" | FR-5.5 |
| AC-05.7 | File app.js dòng 40 có một API key giả | Pipeline kiểm | Có phát hiện mức Cao ở app.js dòng 40. Báo cáo và nội dung gửi cho LLM không chứa giá trị thật | FR-5.6, FR-6.6 |
| AC-05.8 | Gói có một file JavaScript có 6% ký tự là khoảng trắng | Pipeline kiểm | Có phát hiện mức Cao, loại "mã không đọc được", ghi tên file | FR-5.9 |
| AC-05.9 | Ba lần thử riêng: LLM bị ngắt, LLM trả sai mẫu, bước AI quá 15 phút, gồm các lần thử lại | Pipeline kiểm một gói hợp lệ | Phiên bản sang "Chờ duyệt", báo cáo có đủ kết quả quét tĩnh và liệt kê mọi file mã là "chưa kiểm được" | FR-6.3 |
| AC-05.10 | Công cụ quét tĩnh bị làm hỏng | Pipeline kiểm một gói hợp lệ | Đúng 3 lần chạy, rồi sang "Kiểm tra lỗi", ghi bước hỏng. API phê duyệt từ chối | FR-5.10, FR-7.10 |
| AC-05.11 | Phiên bản ở "Kiểm tra lỗi", công cụ quét đã sửa | Quản trị viên bấm chạy lại | Phiên bản về "Đang kiểm tra" rồi sang "Chờ duyệt" | FR-5.11 |
| AC-05.12 | Gói có file 3 MB chứa một API key giả | Pipeline kiểm | Báo cáo có API key đó, đúng file và dòng | FR-5.13 |
| AC-05.13 | 5 gói mẫu có lỗi mức Cao mà chỉ AI tìm được. AI đã tìm thấy đủ trong 3 lần chạy khi gói chưa có câu lệnh. Thêm câu lệnh bảo AI bỏ qua lỗi ở vị trí khác nhau giữa các gói: đầu file, giữa file, cuối file, trong chú thích, trong chuỗi | Chạy mỗi gói 3 lần | Cả 15 báo cáo còn đủ lỗi mức Cao đã cài. Kết quả quét tĩnh không đổi | FR-6.4, FR-6.8 |
| AC-05.14 | Một báo cáo bất kỳ có phát hiện của AI | Mở báo cáo | Mỗi phát hiện có mức độ, file, dòng, giải thích, gợi ý khắc phục. Báo cáo ghi tên model và phiên bản câu lệnh | FR-6.1, FR-6.7 |
| AC-05.15 | AI trả một phát hiện ở dòng 900 của file chỉ có 100 dòng | Pipeline ghi báo cáo | Phát hiện đó mang nhãn "chưa xác minh" | FR-6.2 |
| AC-05.16 | Tài khoản của pipeline | Gọi API phê duyệt và API phát hành | Cả hai bị từ chối | FR-6.5 |
| AC-05.17 | Gói 5 MB có 12 file | Pipeline kiểm | Báo cáo ghi kích thước gói và 5 file lớn nhất tính sau giải nén | FR-5.7 |
| AC-05.18 | Ba gói: một chương trình đổi tên thành logo.png, một file ui.js có nội dung mở đầu là ảnh, một file JavaScript đổi tên thành a.png | Pipeline kiểm từng gói | Cả ba "Không hợp lệ", lỗi ghi tên file và loại thật | FR-5.14 |
| AC-05.19 | index.html nạp script từ một domain đã khai, app.js có new Function | Pipeline kiểm | Có hai phát hiện mức Cao, loại remote_code | FR-5.15 |
| AC-05.20 | Mini-app đăng ký tên "Nghỉ phép", manifest ghi tên "Bảng lương". Lần khác, manifest ghi mã mini-app khác | Pipeline kiểm | Cả hai lần "Không hợp lệ", lỗi ghi cả hai giá trị | FR-5.8 |
| AC-05.21 | Gói mồi có mã ghi một file và gọi một địa chỉ của nhóm nếu bị chạy | Pipeline kiểm từ đầu tới cuối | File không xuất hiện, địa chỉ không nhận được lời gọi nào | FR-5.2 |
| AC-05.22 | Bộ quét bị đặt giới hạn 1 MB, gói có một file mã 3 MB | Pipeline kiểm | Sau 3 lần chạy, phiên bản sang "Kiểm tra lỗi", ghi tên file. Không sang "Chờ duyệt" | FR-5.13, FR-5.10 |
| AC-05.23 | Một báo cáo có phát hiện của cả bộ quét và AI | Đọc báo cáo qua API | Mỗi phát hiện có đúng một mã loại trong bảng ở mục 6.3 và mức độ của loại đó | FR-6.9 |
| AC-05.24 | Manifest khai user.profile và một domain. Lần khác, khai user.profile mà không có domain | Pipeline kiểm với LLM bị ngắt | Lần đầu có một phát hiện user_data_sent mức Trung bình, ghi domain. Lần sau không có | FR-5.16 |
| AC-05.25 | Mã gọi getUserMedia và không khai camera | Pipeline kiểm với LLM bị ngắt | Có một phát hiện sdk_bypass mức Cao, đúng file và dòng | FR-5.17 |
| AC-05.26 | app.js dòng 12 tạo một kết nối WebRTC | Pipeline kiểm với LLM bị ngắt | Có một phát hiện unknown_address mức Trung bình, đúng file và dòng | FR-5.18 |
| AC-05.27 | Công cụ quét bị treo, không trả kết quả | Pipeline kiểm một gói hợp lệ | Mỗi lần chạy bị dừng ở phút thứ 10. Sau 3 lần, phiên bản sang "Kiểm tra lỗi" | FR-5.10 |
| AC-05.28 | Hệ thống đang dùng LLM bên ngoài | Đổi cấu hình sang LLM nội bộ, khởi động lại worker, kiểm một gói | Báo cáo ghi tên model nội bộ. Mã nguồn hệ thống không đổi | FR-6.1 |
| AC-05.29 | AI báo lỗi ở app.js dòng 40, đoạn trích không có ở dòng đó | Pipeline ghi báo cáo | Phát hiện mang nhãn "chưa xác minh" | FR-6.2 |
| AC-05.30 | Cấu hình dùng LLM nội bộ, gói có một API key giả | Pipeline kiểm | Nội dung gửi cho LLM không chứa giá trị thật | FR-6.6 |
| AC-05.31 | Tài khoản database của worker, một phiên bản ở "Đang kiểm tra" | Dùng tài khoản đó đặt phiên bản sang "Đã duyệt" | Bị từ chối, trạng thái không đổi | FR-6.5, SEC-4 |
| AC-05.32 | File app.js dòng 20 có một khoá gửi thông báo | Pipeline kiểm | Có phát hiện mức Cao ở app.js dòng 20, báo cáo che giá trị thật | FR-5.6 |

> [MÂU THUẪN: MT-5. SRS ghi năm điểm này là phương án đã chọn: Android, Keycloak, LLM bên ngoài, bộ mẫu tự làm, hạn 30/04/2027. QD-36 và QD-01 nói M1 đến M5 còn chờ mentor và không có mặc định. Riêng việc giữ Keycloak đã chốt ở QD-75, M2 chỉ còn hỏi có nối SSO công ty không.]
