# Thiết kế module `<tên>`

| | |
|---|---|
| Code | `app/<tên>/` |
| Spec | `specs/entities/<tên>.md`, UC-.. |
| Trạng thái | nháp, đã duyệt |
| Người viết, người duyệt | |

Viết khi module có từ hai use case trở lên. Một thay đổi lẻ thì `design.md` của change là đủ.

## 1. Trách nhiệm

Module làm gì, không làm gì. Không quá năm dòng.

## 2. Cửa vào và cửa ra

| Hàm trong `public.py` | Ai gọi | Trả gì, lỗi gì |
|---|---|---|

| Port trong `application/` | Nối tới | Hỏng thì làm gì |
|---|---|---|

## 3. Dữ liệu

Sơ đồ ER của riêng module, rồi bảng. Mỗi luật bất biến ghi rõ giữ bằng ràng buộc database hay bằng code.

| Bảng | Khoá | Ràng buộc | Index, phục vụ câu truy vấn nào |
|---|---|---|---|

## 4. Trạng thái

Dẫn bảng CT trong file entity. Ghi thêm hàm nào đổi trạng thái và khoá dòng nào.

## 5. Luồng chính

Mỗi UC quan trọng một sequence diagram, tới mức hàm và bảng.

## 6. API

Dẫn `operationId` trong `openapi.yaml`. Chỉ ghi điều file đó không nói được: thứ tự kiểm, vì sao trả mã lỗi đó.

## 7. Giao dịch, chạy lại, chạy cùng lúc

| Việc | Một giao dịch gồm gì | Gửi lại hai lần thì sao | Hai người cùng làm thì sao |
|---|---|---|---|

## 8. Lỗi và nhật ký

| Lỗi | Người dùng thấy gì | Ghi nhật ký gì |
|---|---|---|

## 9. Kiểm thử

Luật nào kiểm ở `domain/` không cần database, luật nào cần database thật. AC và test đối chiếu bằng `check-trace`, không lập bảng ở đây.
