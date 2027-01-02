# Mức độ và mã loại phát hiện

FR-6.9, FR-8.5 và AC-05.23 dẫn bảng này bằng tên cũ "mục 6.3".

| Mức | Khi nào dùng | Ví dụ |
|---|---|---|
| Cao | Lộ dữ liệu, lộ bí mật, vượt quyền, hoặc mã không đọc được. | Mật khẩu ghi cứng. Gửi thông tin người dùng tới tên miền chưa khai báo. File đã minify. |
| Trung bình | Sai khai báo hoặc tăng nguy cơ, chưa gây hại trực tiếp. | Khai báo quyền camera nhưng không dùng. |
| Thấp | Nên sửa, không ảnh hưởng bảo mật. | Gói chứa file thừa có dung lượng lớn. |

Mỗi phát hiện có một mã loại. Mã loại quyết định mức độ, trừ other do AI chọn mức. Báo cáo, đáp án R8 và API dùng chung bảng này.

| Mã loại | Nghĩa | Mức | Ai tìm |
|---|---|---|---|
| hardcoded_secret | API key hoặc mật khẩu ghi cứng | Cao | Quét, AI |
| unreadable_code | File đã minify hoặc bị làm rối | Cao | Quét, AI |
| remote_code | Nạp script từ ngoài gói, hoặc tạo mã từ chuỗi | Cao | Quét, AI |
| sdk_bypass | Tìm cách dùng tính năng của máy không qua SDK | Cao | Quét, AI |
| user_data_leak | Gửi dữ liệu người dùng tới domain chưa khai | Cao | AI |
| user_data_sent | Có thể gửi dữ liệu người dùng tới domain đã khai. Đây là điều cần xem, chưa phải lỗi. Không tính khi đo R8. | Trung bình | Quét, AI |
| undeclared_permission | Dùng quyền mà không khai | Trung bình | Quét |
| unused_permission | Khai quyền mà không dùng | Trung bình | Quét |
| undeclared_domain | Gọi tới domain chưa khai | Trung bình | Quét |
| unknown_address | Địa chỉ ghép lúc chạy, không xác định được | Trung bình | Quét |
| large_file | File thừa, mini-app không dùng tới | Thấp | AI |
| other | Lỗi khác. Khi đo R8, xem FR-8.5. | AI chọn | AI |
