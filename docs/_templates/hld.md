# Kiến trúc hệ thống, bản <x.y>

| | |
|---|---|
| Ngày | YYYY-MM-DD |
| Trạng thái | nháp, đã duyệt |
| Người viết, người duyệt | |
| Thay cho bản | |

Mười một mục theo khung arc42. Mục nào đã có ở nơi khác thì dẫn link, không chép.

## 1. Mục tiêu

Ba đến năm mục tiêu chất lượng quan trọng nhất, mỗi mục tiêu dẫn một mã trong [non-functional.md](../../specs/non-functional.md).

## 2. Ràng buộc

Kỹ thuật, tổ chức, pháp lý. Dẫn [constraints-and-risks.md](../constraints-and-risks.md) và mã QD.

## 3. Bối cảnh

Sơ đồ C4 mức 1: hệ thống, người dùng, hệ thống ngoài. Hệ thống ngoài dẫn [third-party.md](../third-party.md).

## 4. Hướng giải quyết

Các lựa chọn lớn, mỗi lựa chọn một dòng và một mã ADR.

## 5. Các phần của hệ thống

Sơ đồ C4 mức 2, rồi bảng dưới. Chiều gọi giữa các module vẽ riêng.

| Phần | Việc | Công nghệ | Ai được gọi vào | Giữ bí mật gì |
|---|---|---|---|---|

## 6. Luồng chính

Dẫn [sequences.md](../../specs/diagrams/sequences.md). Chỉ vẽ thêm luồng kỹ thuật chưa có ở đó.

## 7. Triển khai

Sơ đồ máy, container, mạng. Bảng môi trường: ở đâu, ai vào được, dữ liệu thật hay giả.

## 8. Khái niệm xuyên suốt

Xác thực và phân quyền, bí mật, nhật ký, xử lý lỗi, giao dịch và chống trùng, cấu hình.

## 9. Quyết định

Dẫn [bảng ADR](../adr/README.md). Không chép lại nội dung.

## 10. Kịch bản chất lượng

Con số chưa đo thì ghi "giả định, đo ở việc nào".

| Khi nào | Hệ thống phải | Số đo | Mã |
|---|---|---|---|

## 11. Rủi ro và nợ kỹ thuật

Dẫn mã RR. Nợ kỹ thuật ghi: ở đâu, vì sao chấp nhận, khi nào trả.
