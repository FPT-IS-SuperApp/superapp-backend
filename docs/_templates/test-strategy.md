# Chiến lược kiểm thử

| | |
|---|---|
| Ngày | YYYY-MM-DD |
| Trạng thái | nháp, đã duyệt |
| Người viết, người duyệt | |

## 1. Phạm vi

Kiểm gì, không kiểm gì, vì sao. Mục tiêu chất lượng dẫn mã trong [non-functional.md](../../specs/non-functional.md).

## 2. Các tầng

| Tầng | Kiểm điều gì | Công cụ | Chạy khi nào | Nằm ở đâu |
|---|---|---|---|---|
| Luật nghiệp vụ | `domain/`, không cần database | | Mỗi PR | |
| Use case theo AC | API và database thật | | Mỗi PR | `tests/use_cases/` |
| Hợp đồng | `openapi.yaml` khớp với route | | Mỗi PR | `tests/test_contract.py` |
| Giữa các repo | App, CMS và API chạy cùng nhau | | Cuối sprint | |
| Trên máy Android thật | WebView, camera, thông báo | Làm tay | Cuối sprint | |
| Hiệu năng | PERF | | Trước mốc bàn giao | |
| Bảo mật | SEC, đường tấn công | | Trước mốc bàn giao | |

## 3. AC nào không có test tự động

| AC hoặc nhóm AC | Vì sao | Kiểm thay bằng gì | Ai kiểm |
|---|---|---|---|

## 4. Dữ liệu và môi trường

Dữ liệu mẫu lấy ở đâu, dựng lại bằng lệnh nào. Không dùng dữ liệu cá nhân thật.

## 5. Máy và trình duyệt

| Loại | Tên, phiên bản | Ai giữ |
|---|---|---|

## 6. Khi nào được đưa bản mới lên

Dẫn [shipping.md](../shipping.md). Chỉ ghi điều kiện riêng về kiểm thử, ví dụ số lỗi nặng còn mở.

## 7. Báo cáo

Kết quả pentest, hiệu năng và đối chiếu spec viết bằng HTML theo [audit-report](../audit-report/README.md).
